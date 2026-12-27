"""Run the bundled offline checks in separate interpreters, one at a time."""
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent

if __name__ == "__main__":
    if sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or later.")
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               MKL_NUM_THREADS="1", PYTHONUTF8="1")
    for path in (
        "shared/check_mellin.py",
        "research/janus-n1/checks/verify.py",
        "research/janus-n1/checks/positivity.py",
        "research/janus-n0/scripts/check.py",
        "research/stress-tensor-four-point/scripts/check.py",
        "overview/five_loop.py",
    ):
        print("\n---", path, "---", flush=True)
        subprocess.run([sys.executable, "-B", path], cwd=HERE, env=env, check=True)
    print("\nAll bundled checks completed. See REPRODUCING.md for their scope.")
