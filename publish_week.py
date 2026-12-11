#!/usr/bin/env python3
"""Publish a week's forecasts (or grades) to this repository.

Forecasts/grades only -- this script copies a prepared CSV into weekNN/,
commits it, and pushes if a git remote is configured. It never generates
projections and contains no model code or parameters.

Usage:
    python3 publish_week.py forecasts 15 path/to/forecasts.csv
    python3 publish_week.py grades    14 path/to/grades.csv

Options:
    --notes PATH   also copy a notes.md into weekNN/
    --no-push      commit only, even if a remote is configured
    --dry-run      show what would happen without writing or committing

Forecasts CSV must have columns: position,rank,player,team,projection,designation
Grades CSV must have at least:   position,rank,player,team,projection,actual,error
"""

import argparse
import csv
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
REQUIRED = {
    "forecasts": ["position", "rank", "player", "team", "projection", "designation"],
    "grades": ["position", "rank", "player", "team", "projection", "actual", "error"],
}
POSITIONS = {"DL", "LB", "DB", "QB", "RB", "WR", "TE"}


def run(*args, check=True):
    return subprocess.run(args, cwd=REPO, capture_output=True, text=True, check=check)


def validate(mode, path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED[mode] if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"error: {path} is missing columns: {', '.join(missing)}")
        rows = list(reader)
    if not rows:
        sys.exit(f"error: {path} has no data rows")
    bad = sorted({r["position"] for r in rows} - POSITIONS)
    if bad:
        sys.exit(f"error: unknown positions in {path}: {', '.join(bad)}")
    return len(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["forecasts", "grades"])
    ap.add_argument("week", type=int, help="NFL week number, e.g. 15")
    ap.add_argument("csv", type=Path, help="prepared forecasts/grades CSV to publish")
    ap.add_argument("--notes", type=Path, help="optional notes.md to copy into weekNN/")
    ap.add_argument("--no-push", action="store_true", help="commit only, do not push")
    ap.add_argument("--dry-run", action="store_true", help="validate and report, change nothing")
    args = ap.parse_args()

    if not 1 <= args.week <= 22:
        sys.exit("error: week must be between 1 and 22")
    if not args.csv.is_file():
        sys.exit(f"error: no such file: {args.csv}")

    n = validate(args.mode, args.csv)
    week_dir = REPO / f"week{args.week:02d}"
    dest = week_dir / f"{args.mode}.csv"
    label = "forecasts (pre-kickoff)" if args.mode == "forecasts" else "grades"
    message = f"Week {args.week} {label}"

    print(f"{args.mode}: {n} rows -> {dest.relative_to(REPO)}")
    print(f"commit message: {message!r}")
    if args.dry_run:
        print("dry run: nothing written")
        return

    week_dir.mkdir(exist_ok=True)
    shutil.copyfile(args.csv, dest)
    paths = [str(dest.relative_to(REPO))]
    if args.notes:
        if not args.notes.is_file():
            sys.exit(f"error: no such file: {args.notes}")
        shutil.copyfile(args.notes, week_dir / "notes.md")
        paths.append(str((week_dir / "notes.md").relative_to(REPO)))

    run("git", "add", *paths)
    staged = run("git", "diff", "--cached", "--name-only").stdout.strip()
    if not staged:
        print("nothing changed; no commit made")
        return
    run("git", "commit", "-m", message)
    print(run("git", "log", "-1", "--oneline").stdout.strip())

    remotes = run("git", "remote").stdout.split()
    if args.no_push:
        print("push skipped (--no-push)")
    elif not remotes:
        print("no git remote configured; committed locally only")
    else:
        branch = run("git", "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
        result = run("git", "push", remotes[0], branch, check=False)
        if result.returncode != 0:
            sys.exit(f"error: push failed\n{result.stderr.strip()}")
        print(f"pushed to {remotes[0]} ({branch})")


if __name__ == "__main__":
    main()
