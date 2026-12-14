"""Start an ACEGEN script with its random seed actually set.

Written by Claude Code (Anthropic) at my request. See AI_USE.md.

At commit 1d3fb41, ACEGEN's reinforce.py imports set_seed but never calls it, so two
REINFORCE runs with the same seed give different molecules. a2c.py and ppo.py do call
it. This calls ACEGEN's own set_seed first and then runs its script unchanged, for
every algorithm alike.

Usage: python seeded_acegen.py <seed> <ACEGEN script> [arguments for that script]
"""

import runpy
import sys

from acegen.script_helpers import set_seed

if __name__ == "__main__":
    seed, script = int(sys.argv[1]), sys.argv[2]
    sys.argv = sys.argv[2:]
    set_seed(seed)
    runpy.run_path(script, run_name="__main__")
