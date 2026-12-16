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

Usage: python seeded_acegen.py [--keep-prefetch] <seed> <ACEGEN script> [script args]
"""

import runpy
import sys

import torchrl.data
from acegen.script_helpers import set_seed


class RepeatableReplayBuffer(torchrl.data.TensorDictReplayBuffer):
    def __init__(self, *args, prefetch=None, **kwargs):
        super().__init__(*args, **kwargs)


if __name__ == "__main__":
    argv = sys.argv[1:]
    keep_prefetch = argv and argv[0] == "--keep-prefetch"
    if keep_prefetch:
        argv = argv[1:]
    seed, script = int(argv[0]), argv[1]
    sys.argv = argv[1:]
    if not keep_prefetch:
        torchrl.data.TensorDictReplayBuffer = RepeatableReplayBuffer
    set_seed(seed)
    runpy.run_path(script, run_name="__main__")
