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

Usage: python seeded_acegen.py <seed> <ACEGEN script> [arguments for that script]
"""

import runpy
import sys

import torchrl.data
from acegen.script_helpers import set_seed


class RepeatableReplayBuffer(torchrl.data.TensorDictReplayBuffer):
    def __init__(self, *args, prefetch=None, **kwargs):
        super().__init__(*args, **kwargs)


if __name__ == "__main__":
    seed, script = int(sys.argv[1]), sys.argv[2]
    sys.argv = sys.argv[2:]
    torchrl.data.TensorDictReplayBuffer = RepeatableReplayBuffer
    set_seed(seed)
    runpy.run_path(script, run_name="__main__")
