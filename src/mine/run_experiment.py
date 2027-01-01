#!/usr/bin/env python3
"""Run one ACEGEN experiment from a config file and log it.

Written by Claude Code (Anthropic) at my request. See AI_USE.md.

ACEGEN is called as a separate program and never edited. For each run this script:
  1. checks the ACEGEN commit and package versions against the config,
  2. runs ACEGEN through seeded_acegen.py, so the same seed gives the same run,
     saving everything to results/raw/<run_id>/,
  3. computes Top-10 AUC with MolScore's own function,
  4. appends one row to results/run_index.csv and one stub to docs/lab_notebook.md.

Step 4 also happens when the run fails or is stopped, with no metric value, because
failed runs have to be reported too.

Run it with the Python of the ACEGEN environment:

    ~/Desktop/acegen-open/.venv/bin/python src/mine/run_experiment.py configs/<file>.yaml

Set ACEGEN_DIR if ACEGEN is not in ~/Desktop/acegen-open.

--smoke-dir DIR checks the plumbing with 256 molecules. Everything goes to DIR,
including copies of the index and notebook, so nothing in this repo changes. A smoke
run is not an experiment and its numbers must never be reported.
"""

import argparse
import csv
import math
import os
import platform
import re
import shutil
import signal
import subprocess
import sys
import time
from datetime import datetime
from importlib.metadata import distributions, version
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
ACEGEN = Path(os.environ.get("ACEGEN_DIR", "~/Desktop/acegen-open")).expanduser()
SMOKE_BUDGET = 256
METRIC_NAME = "Top-10 AUC"


def require_acegen():
    """Fail with one readable line, not a traceback, when ACEGEN is not where we look.

    The path is a default and a laptop's folders move. The version checks below are the
    whole point of this script, so a wrong path must stop the run and say what to set.
    """
    if not (ACEGEN / ".git").is_dir():
        sys.exit(
            f"no ACEGEN git repository at {ACEGEN}\n"
            f"Set ACEGEN_DIR to the folder it was cloned into, for example:\n"
            f'  export ACEGEN_DIR="$HOME/acegen-open"'
        )
    if not (ACEGEN / "acegen" / "__init__.py").is_file():
        sys.exit(
            f"no importable acegen package under {ACEGEN}\n"
            f"ACEGEN_DIR must be the repository root, the folder that holds acegen/."
        )


def git(folder, *args):
    return subprocess.run(
        ["git", "-C", str(folder), *args], capture_output=True, text=True, check=True
    ).stdout.strip()


def measured_versions():
    return {
        "torch": version("torch").split("+")[0],
        "torchrl": version("torchrl"),
        "tensordict": version("tensordict"),
        "rdkit": version("rdkit"),
        "python": platform.python_version(),
        "acegen_version": version("acegen"),
        "acegen_commit": git(ACEGEN, "rev-parse", "HEAD"),
    }


def describe_hardware():
    """CPU, memory, and the device ACEGEN will use: cuda:0 if present, else the CPU."""
    import torch

    if platform.system() == "Darwin":
        def sysctl(key):
            return subprocess.run(
                ["sysctl", "-n", key], capture_output=True, text=True, check=True
            ).stdout.strip()

        cpu, memory = sysctl("machdep.cpu.brand_string"), int(sysctl("hw.memsize"))
        system = f"macOS {platform.mac_ver()[0]}"
    else:
        cpu = platform.processor() or platform.machine()
        memory = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
        system = f"{platform.system()} {platform.release()}"
    device = torch.cuda.get_device_name(0) if torch.cuda.device_count() else "CPU"
    return f"{cpu}; {memory / 2**30:.0f} GB RAM; {system}; trained on {device}"


def load_config(path):
    """Read the config and refuse to start if it contradicts itself."""
    cfg = yaml.safe_load(path.read_text())
    for key in ("run_id", "condition", "algorithm", "task", "acegen", "budget", "provenance"):
        if not cfg.get(key):
            sys.exit(f"{path.name}: {key} is empty")
    if not isinstance(cfg["acegen"].get("seed"), int):
        sys.exit("acegen.seed must be one whole number: one config and one row per run")
    if cfg["task"] != cfg["acegen"]["molscore_task"]:
        sys.exit("task and acegen.molscore_task differ")
    if cfg["budget"]["total_smiles"] != cfg["acegen"]["total_smiles"]:
        sys.exit("budget.total_smiles and acegen.total_smiles differ")
    if cfg.get("prefetch", "off") not in ("off", "shipped"):
        sys.exit("prefetch must be off (repeatable) or shipped (ACEGEN's own prefetch=4)")
    blank = [k for k, v in cfg["acegen"].items() if v is None or v == ""]
    if blank:
        sys.exit(f"acegen settings left blank: {', '.join(blank)}")
    return cfg


def check_provenance(cfg, measured):
    if git(ACEGEN, "status", "--porcelain"):
        sys.exit(f"{ACEGEN} has been edited. It must stay exactly as published.")
    wrong = [
        f"  {key}: config says {cfg['provenance'].get(key)}, installed is {value}"
        for key, value in measured.items()
        if str(cfg["provenance"].get(key)) != value
    ]
    if wrong:
        sys.exit("versions do not match the config:\n" + "\n".join(wrong))


def differences_from_shipped(cfg):
    """Settings in this config that depart from ACEGEN's own file, plus any it lacks."""
    shipped_path = ACEGEN / "scripts" / cfg["algorithm"] / "config_denovo.yaml"
    shipped = yaml.safe_load(shipped_path.read_text())
    unknown = [k for k in cfg["acegen"] if k not in shipped]
    if unknown:
        sys.exit(f"not settings of ACEGEN's {cfg['algorithm']}: {', '.join(unknown)}")
    return {
        k: {"shipped": shipped[k], "this_run": v}
        for k, v in cfg["acegen"].items()
        if v != shipped[k]
    }


def run_acegen(cfg, run_dir):
    """Run ACEGEN's own script. Returns (status, wall-clock seconds)."""
    if cfg.get("wrapper", "seeded_acegen") == "a2c_with_replay":
        # Give A2C the hill-climbing replay REINFORCE has: section 12.12. The wrapper
        # sets the seed and turns prefetching off itself, so it replaces seeded_acegen
        # rather than nesting inside it, and it reads its two sizes from the
        # environment so that a2c.py's own config is never altered.
        wrapper = [str(ROOT / "src/mine/a2c_with_replay.py")]
    else:
        wrapper = [str(ROOT / "src/mine/seeded_acegen.py")]
    if cfg.get("prefetch", "off") == "shipped":
        # Leave ACEGEN's replay buffer exactly as it builds it. Not repeatable from the
        # seed, and never for a main run: see docs/experimental_design.md section 12.4.
        wrapper.append("--keep-prefetch")
    if cfg.get("replay_priority", "as_built") == "legacy":
        # Rank replay molecules by the whole reward tensor, as acegen-open tag 1.0 did.
        # Never for a main run: see docs/experimental_design.md section 12.11.
        wrapper.append("--legacy-priority")
    command = [
        sys.executable,
        *wrapper, str(cfg["acegen"]["seed"]),
        str(ACEGEN / "scripts" / cfg["algorithm"] / f"{cfg['algorithm']}.py"),
        "--config-name", "config_denovo",
        *(f"{key}={value}" for key, value in cfg["acegen"].items()),
        f"log_dir='{run_dir}'",
    ]
    if shutil.which("caffeinate"):
        command = ["caffeinate", "-i", *command]  # stop the Mac idling to sleep
    (run_dir / "command.txt").write_text("\n".join(command) + "\n")

    # ACEGEN is installed editable, so site-packages holds only a finder that points at
    # the absolute path it was installed from. When that path moves, `import acegen`
    # fails while the package metadata still resolves. Naming the repository on the
    # child's PYTHONPATH makes the import work from wherever ACEGEN_DIR now points.
    # It adds a path; it does not modify a single ACEGEN file.
    env = dict(os.environ)
    if cfg.get("wrapper") == "a2c_with_replay":
        env["ACEGEN_REPLAY_BUFFER_SIZE"] = str(cfg.get("replay_buffer_size", 100))
        env["ACEGEN_REPLAY_BATCH_SIZE"] = str(cfg.get("replay_batch_size", 10))
    env["PYTHONPATH"] = os.pathsep.join(
        [str(ACEGEN)] + ([env["PYTHONPATH"]] if env.get("PYTHONPATH") else [])
    )

    start = time.time()
    with (run_dir / "console.log").open("wb") as log:
        process = subprocess.Popen(
            command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env
        )
        try:
            while chunk := process.stdout.read1(4096):
                log.write(chunk)
                sys.stdout.buffer.write(chunk)
                sys.stdout.flush()
            status = "complete" if process.wait() == 0 else "failed"
        except KeyboardInterrupt:
            process.terminate()
            process.wait()
            status = "aborted"
    elapsed = time.time() - start
    if cfg.get("wrapper") == "a2c_with_replay" and status == "complete":
        # The wrapper can load, run and exit cleanly while contributing nothing: every
        # pilot from 30 to 31 December 2026 did exactly that. Such a run is an ORDINARY
        # A2C run, and logging it under condition addreplay_tuned would put a number in
        # the paper that the condition's name misdescribes. The wrapper counts the
        # gradient steps a replayed batch entered and prints the count on exit, so the
        # count is checked here and the run is marked failed when it is absent or zero.
        console = (run_dir / "console.log").read_text(errors="replace")
        entered = re.findall(r"hill-climbing replay entered (\d+) gradient steps", console)
        if not entered or int(entered[-1]) == 0:
            print(
                "[run_experiment] the replay wrapper contributed to no gradient step, so "
                "this is an ordinary A2C run and is recorded as failed, not as "
                f"{cfg['condition']}.",
                file=sys.stderr,
            )
            status = "failed"
    return status, elapsed


def top_10_auc(run_dir, budget):
    """Area under the curve of the mean score of the ten best molecules so far.

    MolScore's function, at MolOpt's settings: valid and unique molecules only, the
    first `budget` molecules, sampled every 100, divided by `budget`.
    """
    import pandas as pd
    from moleval.metrics.score_metrics import ScoreMetrics

    (scores_file,) = run_dir.glob("acegen_*/scores.csv")
    scores = pd.read_csv(scores_file, index_col=0)
    if len(scores) < budget:
        raise ValueError(f"only {len(scores)} of {budget} molecules were scored")
    (task_file,) = scores_file.parent.glob("*_config.json")
    endpoint = yaml.safe_load(task_file.read_text())["scoring"]["method"]
    metrics = ScoreMetrics(scores=scores, budget=budget)
    (value,) = metrics.top_auc(
        scores=metrics.scores, budget=budget, top_n=[10], endpoint=endpoint
    ).values()
    if not math.isfinite(value):
        raise ValueError(f"metric is {value}")
    return float(value)


def append_row(index, row):
    with index.open(newline="") as f:
        header = next(csv.reader(f))
    unknown = set(row) - set(header)
    if unknown:
        sys.exit(f"run_index.csv has no column for {', '.join(sorted(unknown))}")
    if not index.read_bytes().endswith(b"\n"):
        with index.open("a") as f:
            f.write("\n")
    with index.open("a", newline="") as f:
        csv.DictWriter(f, fieldnames=header, lineterminator="\n").writerow(row)


def append_notebook_stub(notebook, row):
    score = row["metric_value"] or "none"
    with notebook.open("a") as f:
        f.write(
            f"\n### {row['run_id']} - {row['date']}\n"
            f"- What: one {row['algorithm']} run on {row['task']}, condition "
            f"{row['condition']}, seed {row['seed']}, {row['budget']} molecules\n"
            f"- Why: <fill in>\n"
            f"- Config: {row['config_path']}\n"
            f"- Result: {row['status']}. {row['metric_name']}: {score}. "
            f"Wall clock: {row['wall_clock_s']} s. <what you noticed>\n"
            f"- Problems / what did not work: <fill in>"
            f"{' Logged by the script: ' + row['notes'] if row['notes'] else ''}\n"
        )


def main():
    parser = argparse.ArgumentParser(description="Run and log one ACEGEN experiment.")
    parser.add_argument("config", type=Path)
    parser.add_argument("--smoke-dir", type=Path)
    args = parser.parse_args()

    config_path = args.config.resolve()
    # configs/ or any folder inside it, so the 64 tuning configs can live in
    # configs/tuning/ without 64 files crowding the top level. The point of the check
    # is to refuse a config from outside the repo, which this still does.
    if (ROOT / "configs") not in config_path.parents:
        sys.exit("the config must be a file in this repo's configs/ folder")
    cfg = load_config(config_path)
    require_acegen()
    measured = measured_versions()
    check_provenance(cfg, measured)
    differences = differences_from_shipped(cfg)
    hardware = describe_hardware()

    raw, index, notebook = (
        ROOT / "results/raw", ROOT / "results/run_index.csv", ROOT / "docs/lab_notebook.md"
    )
    notes = ""
    if args.smoke_dir:
        out = args.smoke_dir.resolve()
        if out == ROOT or ROOT in out.parents:
            sys.exit("--smoke-dir must be outside this repo")
        out.mkdir(parents=True, exist_ok=True)
        index, notebook = (Path(shutil.copy(p, out)) for p in (index, notebook))
        raw = out / "raw"
        cfg["acegen"]["total_smiles"] = SMOKE_BUDGET
        notes = "SMOKE TEST, not a result"

    run_dir = raw / cfg["run_id"]
    with index.open(newline="") as f:
        used = {row["run_id"] for row in csv.DictReader(f)}
    if run_dir.exists() or cfg["run_id"] in used:
        sys.exit(
            f"{cfg['run_id']} has already been run. Nothing was overwritten. To run "
            "again, copy the config under a new name with a new run_id."
        )
    repo_commit = git(ROOT, "rev-parse", "HEAD")
    if git(ROOT, "status", "--porcelain", "--", "src", str(config_path)):
        repo_commit += "-dirty"  # the code or config was not committed as run

    # Closing the Terminal window, or a cluster ending the job, is logged like Ctrl+C.
    for stop in (signal.SIGHUP, signal.SIGTERM):
        signal.signal(stop, signal.default_int_handler)

    run_dir.mkdir(parents=True)
    shutil.copy(config_path, run_dir / "config.yaml")
    (run_dir / "packages.txt").write_text(
        "\n".join(sorted({f"{d.name}=={d.version}" for d in distributions()})) + "\n"
    )
    (run_dir / "differences_from_shipped.yaml").write_text(yaml.safe_dump(differences))
    print(f"run_id:   {cfg['run_id']}\nhardware: {hardware}\nsaving to {run_dir}")
    print(f"differences from ACEGEN's shipped config: {differences or 'none'}\n")

    date = datetime.now().strftime("%Y-%m-%d")
    budget = cfg["acegen"]["total_smiles"]
    status, seconds = run_acegen(cfg, run_dir)
    value = ""
    if status == "complete":
        try:
            value = f"{top_10_auc(run_dir, budget):.6f}"
        except Exception as error:  # log the run whatever went wrong with its score
            status = "inconclusive"
            notes = f"{notes} No metric: {type(error).__name__}: {error}".strip()

    row = {
        "run_id": cfg["run_id"], "date": date, "algorithm": cfg["algorithm"],
        "task": cfg["task"], "condition": cfg["condition"],
        "trial_id": cfg.get("trial_id", ""),
        "config_path": os.path.relpath(config_path, ROOT),
        "seed": cfg["acegen"]["seed"], "budget": budget, "budget_difference": "",
        "status": status, "metric_name": METRIC_NAME, "metric_value": value,
        "wall_clock_s": f"{seconds:.1f}", "hardware": hardware, **measured,
        "repo_commit": repo_commit, "notes": notes,
    }
    append_row(index, row)
    append_notebook_stub(notebook, row)

    print(f"\nstatus:     {status}\n{METRIC_NAME}: {value or 'none'}")
    print(f"wall clock: {seconds / 60:.1f} minutes\nlogged in   {index}\n            {notebook}")
    return 0 if status == "complete" else 1


if __name__ == "__main__":
    sys.exit(main())
