"""Give ACEGEN's A2C the same hill-climbing experience replay its REINFORCE has.

Written by Claude Code (Anthropic) at Carl Sabbagh's request, 30 December 2026.
Declared in section 12.12 of docs/experimental_design.md before any run.

*** UNTESTED. It has never been executed, because ACEGEN is not installed in the
*** container this was written in. Only its syntax has been checked. The pilot run
*** declared in design 12.12 exists to make it work. Log nothing until a run completes
*** and the assertion at the bottom has fired.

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

# Read from the environment rather than from hydra, so that a2c.py's own config is
# untouched and the wrapper cannot silently change a shipped setting.
BUFFER_SIZE = int(os.environ.get("ACEGEN_REPLAY_BUFFER_SIZE", "100"))
REPLAY_BATCH = int(os.environ.get("ACEGEN_REPLAY_BATCH_SIZE", "10"))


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
            with torch.no_grad():
                replay_batch = LIVE_GAE(replay_batch)
            REPLAY_CONTRIBUTIONS += 1
            yield torch.cat([batch, replay_batch], 0)

    def extend_and_fill_the_hill_climber(self, data, *args, **kwargs):
        """After a2c.py loads its on-policy batch, add the same molecules to the climber.

        Deduplicated by "action" and ranked by reward, as reinforce.py does.
        """
        result = original_extend(self, data, *args, **kwargs)
        global REPLAY_BUFFER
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
