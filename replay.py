"""Recalculate the published results from the archived verdicts."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
ANALYSES = (
    "analysis/reproduce.py",
    "analysis/confidence_selection.py",
    "analysis/grading_metrics.py",
    "analysis/paired_review.py",
    "analysis/output_tokens.py",
)
RENDERERS = ("report/render_selection.py", "report/final/render.py")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", action="store_true", help="also rebuild the figures and papers")
    args = parser.parse_args()
    for script in ANALYSES + (RENDERERS if args.pdf else ()):
        print(f"Running {script}", flush=True)
        subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(ROOT / script)],
            cwd=ROOT, check=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE":"1"},
        )


if __name__ == "__main__":
    main()

