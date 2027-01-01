"""Give ACEGEN's A2C the same hill-climbing experience replay its REINFORCE has.

Written by Claude Code (Anthropic) at Carl Sabbagh's request, 30 December 2026.
Declared in section 12.12 of docs/experimental_design.md before any run.

*** PILOT 1 FAILED, 30 December 2026, and this is the corrected version, itself not yet
*** run. The first pilot reached a gradient step and raised inside torchrl's GAE at
*** _call_value_nets: "Tensors must have same number of dimensions: got 1 and 2". The
*** sampled replay batch carries the trajectory outside its batch size, so GAE mistook
*** the molecule dimension for time. iter_with_replay now rebuilds the time dimension
*** before calling the critic. The guard at the bottom worked as designed: it refused the
*** run rather than let an ordinary A2C run be logged under this condition.
*** PILOT 2 FAILED, 30 December 2026, earlier in the step than pilot 1: torch.cat refused
*** to join the fresh and replayed batches because the buffer adds two keys of its own,
*** "priority" and "priority_weight", that a fresh batch does not carry. Both are dropped
*** now. The guard refused that run too.
*** PILOT 3 FAILED, 31 December 2026, in torch.cat again: "Tensors must have same number
*** of dimensions: got 2 and 1". The rank check added after pilot 2 did not catch it
*** because it compared TOP-LEVEL keys only, so a nested leaf was never looked at. Both
*** batches are now compared leaf by leaf, nested keys included, and the first mini-batch
*** prints every leaf's shape in both batches, so a fourth failure names the entry.
*** The guard refused that run too.
*** PILOT 4 FAILED, 31 December 2026, LATER THAN ANY BEFORE IT. The leaf-by-leaf check
*** worked: the only disagreement was "index", the sampler's own row number, which is
*** droppable, and the two batches joined into 74 molecules of 200 steps. It then failed
*** giving the merged batch its time dimension: "Not all dim names match, got ['time'] and
*** [None]". The replayed batch is now given that name before the join. The guard refused
*** that run too.
*** PILOT 5 COMPLETED, 1 January 2027: 256 of 256 molecules and replay in all 4 of that
*** budget's gradient steps. The first FULL run then failed at 5,567 of 10,000 molecules,
*** after 86 good gradient steps, naming the merged batch's time dimension: the fresh and
*** replayed batches disagree about the names of their NESTED entries and tensordict
*** refuses to read a stacked entry's names when its members disagree. A short pilot
*** never reached the iteration where that happens. The wrapper now TELLS GAE which
*** dimension is time (time_dim = -1, which torchrl reads before any name) and names
*** nothing itself, so no name is ever read on the path.
*** Log nothing until a run completes and that guard reports a non-zero count.

WHAT IT DOES

ACEGEN's reinforce.py has a hill climber: a replay buffer whose writer is a
TensorDictMaxValueWriter ranked on "priority", so it holds the BEST-SCORING molecules seen
so far rather than the most recent, sampled with probability proportional to score, with
their loss concatenated onto the fresh batch's before averaging. a2c.py has none of it: its
only buffer is an on-policy mini-batch sampler with SamplerWithoutReplacement.

This wrapper adds that hill climber to a2c.py WITHOUT EDITING IT, in the same way
seeded_acegen.py sets the seed and turns prefetching off: by patching the classes a2c.py
imports, then running a2c.py unchanged through runpy.

THE DESIGN DECISION, pre-registered in a2c_replay_design.md section 4: a replayed
molecule's advantage is RECOMPUTED with the live critic before its loss is taken, because
A2C's update assumes the advantage corresponds to the value function being trained. Reusing
the stored advantage would confound the mechanism with a stale critic. The live GAE module
is captured for that purpose by patching GAE.__init__, which a2c.py calls once.

HOW THE REPLAY LOSS IS MIXED IN

reinforce.py concatenates PER-MOLECULE losses and averages:
    loss = torch.cat((loss, replay_loss), 0); loss = loss.mean()
Here the replayed molecules are concatenated onto the mini-batch BEFORE A2CLoss sees it, so
A2C's own masked mean averages over fresh and replayed molecules together, weighting each
molecule equally. That is the same averaging, reached through A2C's own loss path rather
than around it.

USAGE
    python a2c_with_replay.py <seed> <path to acegen>/scripts/a2c/a2c.py [hydra args]

It sets the seed and turns prefetching off itself, exactly as seeded_acegen.py does, so it
replaces that wrapper rather than nesting inside it.

CONFIG KEYS IT READS, with the same names and defaults reinforce.py uses:
    experience_replay: true
    replay_buffer_size: 100
    replay_batch_size: 10
"""

import atexit
import os
import runpy
import sys

import torch
import torchrl.data
from torchrl.data import LazyTensorStorage, TensorDictMaxValueWriter
from torchrl.data.replay_buffers.samplers import PrioritizedSampler
from torchrl.objectives.value.advantages import GAE
from tensordict.utils import isin

from acegen.script_helpers import set_seed

# How many times a replayed batch actually entered a gradient step. If this is still zero
# when the run ends, the wrapper did nothing and the run is an ordinary A2C run that must
# not be logged as A2C-with-replay.
REPLAY_CONTRIBUTIONS = 0

# Captured from a2c.py, which builds exactly one of each.
LIVE_GAE = None

REPLAY_BUFFER = None

# Steps per molecule, read off a2c.py's own collected batch at the first extend.
TIME_STEPS = None

# Read from the environment rather than from hydra, so that a2c.py's own config is
# untouched and the wrapper cannot silently change a shipped setting.
BUFFER_SIZE = int(os.environ.get("ACEGEN_REPLAY_BUFFER_SIZE", "100"))
REPLAY_BATCH = int(os.environ.get("ACEGEN_REPLAY_BATCH_SIZE", "10"))

# Entries that are the buffer's or the logger's bookkeeping rather than part of the
# molecule, and so may be dropped when the fresh and replayed batches disagree on their
# rank. "SMILES" is written by generate_complete_smiles and read by nothing after it in
# a2c.py; "index" is the sampler's own row number. Neither reaches A2CLoss, the advantage
# module or the prior. No other key may be dropped.
DROPPABLE_KEYS = {"SMILES", "index"}


class RepeatableReplayBuffer(torchrl.data.TensorDictReplayBuffer):
    """a2c.py's own on-policy sampler, with prefetching off so runs repeat from the seed.

    Identical in purpose to the class of the same name in seeded_acegen.py.
    """

    def __init__(self, *args, prefetch=None, **kwargs):
        super().__init__(*args, **kwargs)


def _make_hill_climbing_buffer(device):
    """The five properties of reinforce.py's buffer, reproduced exactly."""
    storage = LazyTensorStorage(BUFFER_SIZE, device=device)
    return torchrl.data.TensorDictReplayBuffer(
        storage=storage,
        sampler=PrioritizedSampler(storage.max_size, alpha=1.0, beta=1.0),
        batch_size=REPLAY_BATCH,
        writer=TensorDictMaxValueWriter(rank_key="priority"),
        priority_key="priority",
    )


def _capture_gae():
    """Keep a reference to the GAE module a2c.py builds, to recompute advantages with."""
    original_init = GAE.__init__

    def init_and_capture(self, *args, **kwargs):
        original_init(self, *args, **kwargs)
        global LIVE_GAE
        LIVE_GAE = self
        # torchrl's ValueEstimatorBase._get_time_dim reads self.time_dim FIRST and only
        # falls back to the tensordict's dimension NAMES when it is None (advantages.py
        # at tag v0.11.1, lines 414 to 428). Naming the merged batch's time dimension is
        # what run a2c_albuterol_addreplay_tuned_s101 of 1 January 2027 died of, after 86
        # good gradient steps: the fresh and replayed batches disagreed about the names
        # of their NESTED entries and tensordict refuses to read a stacked entry's names
        # when its members disagree. Saying which dimension is time removes every read of
        # a name from the path. -1 is the same dimension the names gave on BOTH the
        # collector's own [molecule, step] batch and the merged [74, step] one, so
        # a2c.py's own call to this module is unchanged.
        self.time_dim = -1

    GAE.__init__ = init_and_capture


def _patch_the_buffer_iteration():
    """Mix the hill climber's molecules into every mini-batch a2c.py trains on.

    a2c.py does `buffer.extend(data)` then `for j, batch in enumerate(buffer)`. Patching
    __iter__ is the one seam that reaches every mini-batch without touching the file.
    """
    original_iter = torchrl.data.TensorDictReplayBuffer.__iter__
    original_extend = torchrl.data.TensorDictReplayBuffer.extend

    def iter_with_replay(self):
        global REPLAY_CONTRIBUTIONS
        for batch in original_iter(self):
            if REPLAY_BUFFER is None or len(REPLAY_BUFFER) <= REPLAY_BATCH:
                yield batch
                continue
            replay_batch = REPLAY_BUFFER.sample()
            if LIVE_GAE is None:
                raise RuntimeError(
                    "no GAE module was captured, so a replayed molecule's advantage "
                    "cannot be recomputed with the live critic. Section 4 of "
                    "a2c_replay_design.md forbids reusing the stored advantage. "
                    "Do not log this run."
                )
            if TIME_STEPS is None:
                raise RuntimeError(
                    "the collected batch's trajectory length was never captured, so a "
                    "replayed molecule cannot be reshaped for the critic. Do not log "
                    "this run."
                )
            # The buffer adds two keys of its own that the fresh batch does not carry:
            # "priority", which this wrapper sets so the max-value writer can rank
            # molecules by score, and "priority_weight", the importance weight the
            # prioritised sampler returns. torch.cat checks keys strictly and refuses two
            # tensordicts that disagree, which is where the pilot of 30 December 2026
            # failed. Both are the buffer's bookkeeping and not part of a molecule, so
            # they are dropped. Dropping the importance weight is also what reinforce.py
            # does: it concatenates the replayed losses with the fresh ones and takes one
            # mean, with no importance correction.
            # The pilots of 30 and 31 December 2026 both failed inside torch.cat on an
            # entry this check never reached: it compared TOP-LEVEL keys only, so a
            # nested leaf that the climber adds, drops or reshapes was invisible to it.
            # Both batches are now compared leaf by leaf, nested keys included, and the
            # first mini-batch prints every leaf's shape in both so that a third failure
            # names the entry instead of raising inside torch.cat.
            def _leaf_shapes(td):
                return {
                    key: tuple(getattr(td.get(key), "shape", ()))
                    for key in td.keys(include_nested=True, leaves_only=True)
                }

            fresh_leaves = _leaf_shapes(batch)
            replay_leaves = _leaf_shapes(replay_batch)
            if REPLAY_CONTRIBUTIONS == 0:
                print(
                    "[a2c_with_replay] leaf shapes, fresh | replayed:\n"
                    + "\n".join(
                        "    {!r}: {} | {}".format(
                            key,
                            fresh_leaves.get(key, "absent"),
                            replay_leaves.get(key, "absent"),
                        )
                        for key in sorted(
                            set(fresh_leaves) | set(replay_leaves), key=repr
                        )
                    ),
                    file=sys.stderr,
                )
            extra = set(replay_leaves) - set(fresh_leaves)
            if extra:
                replay_batch = replay_batch.exclude(*sorted(extra, key=repr))
                replay_leaves = _leaf_shapes(replay_batch)
            absent = set(fresh_leaves) - set(replay_leaves)
            if absent:
                raise RuntimeError(
                    "the replayed batch is missing entries the fresh batch carries: "
                    f"{sorted(absent, key=repr)}. Dropping them from the fresh batch "
                    "would change ordinary A2C's own update, so the run stops here. "
                    "Do not log this run."
                )
            # A second way the two batches disagree. A molecule that has been through the
            # hill climber loses the trajectory dimension on some entries, because the
            # climber stores one molecule per slot while the fresh batch still carries
            # [molecule, step]. torch.cat then refuses with "Tensors must have same number
            # of dimensions", which is how the pilot of 31 December 2026 failed. Only
            # bookkeeping entries may be dropped to fix it: anything the loss or the
            # critic reads must match, and a silent drop there would change the update.
            mismatched = {
                key: (fresh_leaves[key], replay_leaves[key])
                for key in fresh_leaves
                if len(fresh_leaves[key]) != len(replay_leaves[key])
            }
            if mismatched and REPLAY_CONTRIBUTIONS == 0:
                print(
                    "[a2c_with_replay] rank mismatch between the fresh and replayed "
                    f"batches: {mismatched}",
                    file=sys.stderr,
                )
            if mismatched:
                undroppable = [k for k in mismatched if k not in DROPPABLE_KEYS]
                if undroppable:
                    raise RuntimeError(
                        "the fresh and replayed batches disagree on the rank of "
                        f"{undroppable}, which the loss or the critic reads, so they "
                        "cannot be joined without changing the update. Shapes: "
                        f"{ {k: mismatched[k] for k in undroppable} }. Do not log this "
                        "run."
                    )
                batch = batch.exclude(*sorted(mismatched))
                replay_batch = replay_batch.exclude(*sorted(mismatched))
            # Pilot 4, 31 December 2026: the join itself now succeeds, and the run
            # then failed where the merged batch is given its time dimension, with
            # "Not all dim names match, got ['time'] and [None]". The fresh batch
            # carries the collector's "time" name on its second dimension while the
            # replayed one carries no names at all, because the climber stores one
            # molecule per slot. The cat then produced a tensordict whose nested
            # entries disagree about their names, and any later name assignment raises.
            # The replayed batch is therefore given the same batch size and the same
            # dimension name BEFORE the join, nested entries included. No tensor is
            # changed: every replayed entry already carries its 200 steps, the
            # trajectory was missing only from the batch size.
            def _restore_the_time_dimension(td):
                if len(td.batch_size) >= 2:
                    return td
                td = td.clone(False)
                for key in list(td.keys()):
                    value = td.get(key)
                    if hasattr(value, "batch_size"):
                        td.set(key, _restore_the_time_dimension(value))
                td.batch_size = [td.batch_size[0], TIME_STEPS]
                return td

            replay_batch = _restore_the_time_dimension(replay_batch)
            merged = torch.cat([batch, replay_batch], 0)
            if REPLAY_CONTRIBUTIONS == 0:
                print(
                    f"[a2c_with_replay] dropped buffer-only keys {sorted(extra)}",
                    file=sys.stderr,
                )
            if REPLAY_CONTRIBUTIONS == 0:
                print(
                    f"[a2c_with_replay] fresh {tuple(batch.batch_size)} + replayed "
                    f"{tuple(replay_batch.batch_size)} -> merged "
                    f"{tuple(merged.batch_size)}, time steps {TIME_STEPS}",
                    file=sys.stderr,
                )
            # GAE needs the trajectory dimension in the batch size and marked as time.
            # a2c.py calls it on the collector's output, which is [num_envs, time] with
            # that name set; by the time the buffer gives a mini-batch back the time
            # dimension has moved out of the batch size, and GAE then mistakes the
            # molecule dimension for time and fails inside _call_value_nets. The pilot of
            # 30 December 2026 failed there. A shallow clone shares the same tensors, so
            # this reshapes the view and copies nothing.
            shaped = merged.clone(False)
            if len(shaped.batch_size) == 1:
                shaped.batch_size = [shaped.batch_size[0], TIME_STEPS]
            with torch.no_grad():
                shaped = LIVE_GAE(shaped)
            # GAE is built with average_gae=True, which standardises the advantage over
            # whatever batch it is given. Recomputing on the REPLAYED MOLECULES ALONE
            # would centre ten uniformly high-scoring molecules on zero and erase the very
            # signal the hill climber exists to supply, so fresh and replayed molecules
            # are standardised together, as reinforce.py concatenates the two sets of
            # losses before averaging them. The fresh molecules' advantages therefore
            # differ from ordinary A2C's by the normalising statistics of ten extra
            # molecules; their ordering is unchanged. Declared in design section 12.12.
            for key in (
                LIVE_GAE.tensor_keys.advantage,
                LIVE_GAE.tensor_keys.value_target,
            ):
                merged.set(key, shaped.get(key))
            REPLAY_CONTRIBUTIONS += 1
            yield merged

    def extend_and_fill_the_hill_climber(self, data, *args, **kwargs):
        """After a2c.py loads its on-policy batch, add the same molecules to the climber.

        Deduplicated by "action" and ranked by reward, as reinforce.py does.
        """
        result = original_extend(self, data, *args, **kwargs)
        global REPLAY_BUFFER, TIME_STEPS
        if TIME_STEPS is None and len(data.batch_size) == 2:
            TIME_STEPS = int(data.batch_size[1])
        if REPLAY_BUFFER is self:
            return result
        if REPLAY_BUFFER is None:
            REPLAY_BUFFER = _make_hill_climbing_buffer(data.device)
        replay_data = data.clone()
        # MaxValueWriter is not compatible with storages of more than one dimension.
        replay_data.batch_size = [replay_data.batch_size[0]]
        if len(REPLAY_BUFFER) > 0:
            is_duplicated = isin(
                input=replay_data, key="action", reference=REPLAY_BUFFER[:]
            )
            replay_data = replay_data[~is_duplicated]
        if len(replay_data) > 0:
            reward = replay_data.get(("next", "reward"))
            # One value per molecule, as reinforce.py does at the commit we build from.
            # The tag 1.0 form, set("priority", reward), passes the whole reward tensor
            # with its time dimension and RAISES under torchrl 0.11.1: the smoke run of
            # 26 December failed on exactly that line. See design section 12.11.
            replay_data.set(
                "priority", reward.reshape(reward.shape[0], -1).max(dim=-1).values
            )
            REPLAY_BUFFER.extend(replay_data)
        return result

    torchrl.data.TensorDictReplayBuffer.__iter__ = iter_with_replay
    torchrl.data.TensorDictReplayBuffer.extend = extend_and_fill_the_hill_climber


def _require_it_fired():
    if REPLAY_CONTRIBUTIONS == 0:
        sys.stderr.write(
            "FAILED: no replayed batch ever entered a gradient step, so this run is an "
            "ordinary A2C run and must not be logged as A2C-with-replay.\n"
        )
        sys.stderr.flush()
        # os._exit, because a non-zero exit from atexit is not otherwise honoured.
        os._exit(3)
    sys.stderr.write(
        f"hill-climbing replay entered {REPLAY_CONTRIBUTIONS} gradient steps\n"
    )


if __name__ == "__main__":
    argv = sys.argv[1:]
    seed, script = int(argv[0]), argv[1]
    sys.argv = argv[1:]
    torchrl.data.TensorDictReplayBuffer = RepeatableReplayBuffer
    _capture_gae()
    _patch_the_buffer_iteration()
    atexit.register(_require_it_fired)
    set_seed(seed)
    runpy.run_path(script, run_name="__main__")
