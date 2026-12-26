"""Start an ACEGEN script so that the same seed gives the same run.

Written by Claude Code (Anthropic) at my request. See AI_USE.md.

Two things stop runs repeating at ACEGEN commit 1d3fb41:

  1. reinforce.py imports set_seed but never calls it. a2c.py and ppo.py do call it.
  2. a2c.py and ppo.py build their replay buffer with prefetch=4, which draws
     mini-batches in background threads. Those threads share PyTorch's random numbers
     with the code that generates molecules, so the order of draws depends on timing.

This sets the seed with ACEGEN's own set_seed, turns prefetching off, and then runs
ACEGEN's script unchanged. It is used for every algorithm alike. The settings in the
config are untouched. One side effect for A2C at its shipped settings: prefetching
trained twice on the first batch of molecules, and without it every batch is used once.
REINFORCE does not prefetch, so only the seed changes there.

With --keep-prefetch the buffer is left exactly as ACEGEN builds it, prefetch=4 and
all, and only the seed is set. Runs are then NOT repeatable from the seed, which is the
point: it is how ACEGEN's own published version behaves, and the diag_prefetch condition
uses it to measure what the prefetching change is worth. Never use it for a main run.

With --legacy-priority, REINFORCE's replay buffer ranks molecules the way it did at
tag 1.0 of acegen-open, the release that published the table this study reproduces.
At that tag the line read

    replay_data.set("priority", reward)

and at the commit we build from it reads

    replay_data.set("priority", reward.reshape(reward.shape[0], -1).max(dim=-1).values)

so the priority went from the whole reward tensor, which carries a time dimension, to one
value per molecule. The reading of every outcome is fixed in advance in section 12.11 of
docs/experimental_design.md, committed before these runs. Never use it for a main run.

ACEGEN's own file is NOT edited. The flag replaces the value passed under the key
"priority" with the reward tensor the same TensorDict already holds, which is exactly what
the earlier line set, and leaves every other key alone. If the substitution never fires,
the run would silently be an ordinary tuned run logged under a diagnostic name, so the
wrapper fails with a non-zero exit instead of letting that reach the index.

Usage: python seeded_acegen.py [--keep-prefetch] [--legacy-priority] <seed> <script> [args]
"""

import atexit

import runpy
import sys

import tensordict
import torchrl.data
from acegen.script_helpers import set_seed


class RepeatableReplayBuffer(torchrl.data.TensorDictReplayBuffer):
    def __init__(self, *args, prefetch=None, **kwargs):
        super().__init__(*args, **kwargs)


PRIORITY_SUBSTITUTIONS = 0


def use_legacy_priority():
    """Rank replay molecules by the whole reward tensor, as acegen-open tag 1.0 did."""
    original_set = tensordict.TensorDict.set

    def set_with_legacy_priority(self, key, value, *args, **kwargs):
        if key == "priority":
            reward = self.get(("next", "reward"), None)
            if reward is None:
                raise RuntimeError(
                    "priority was set on a TensorDict holding no ('next', 'reward'), so "
                    "the tag 1.0 line cannot be reproduced. Do not log this run."
                )
            global PRIORITY_SUBSTITUTIONS
            PRIORITY_SUBSTITUTIONS += 1
            value = reward
        return original_set(self, key, value, *args, **kwargs)

    tensordict.TensorDict.set = set_with_legacy_priority

    def require_it_fired():
        if PRIORITY_SUBSTITUTIONS == 0:
            sys.stderr.write(
                "FAILED: --legacy-priority was asked for and no priority was ever set, "
                "so this run is an ordinary run and must not be logged as a diagnostic. "
                "Check that experience_replay is true in the config.\n"
            )
            # os._exit, because a non-zero exit from atexit is not otherwise honoured.
            sys.stderr.flush()
            import os

            os._exit(3)
        sys.stderr.write(
            f"legacy replay priority used for {PRIORITY_SUBSTITUTIONS} buffer writes\n"
        )

    atexit.register(require_it_fired)


if __name__ == "__main__":
    argv = sys.argv[1:]
    keep_prefetch = legacy_priority = False
    while argv and argv[0] in ("--keep-prefetch", "--legacy-priority"):
        keep_prefetch |= argv[0] == "--keep-prefetch"
        legacy_priority |= argv[0] == "--legacy-priority"
        argv = argv[1:]
    seed, script = int(argv[0]), argv[1]
    sys.argv = argv[1:]
    if not keep_prefetch:
        torchrl.data.TensorDictReplayBuffer = RepeatableReplayBuffer
    if legacy_priority:
        use_legacy_priority()
    set_seed(seed)
    runpy.run_path(script, run_name="__main__")
