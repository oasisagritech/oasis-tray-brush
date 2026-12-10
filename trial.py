"""Allocate independent units within blocks, or evaluate a complete blocked trial."""
import argparse
import csv
import math
import random
import statistics
import sys
from pathlib import Path

ARMS = ['sham', 'five', 'ten']
CONTRASTS = {'five_minus_sham': [-1, 1, 0], 'ten_minus_sham': [-1, 0, 1]}
REPEATS = 1


def allocate(blocks, seed):
    rng = random.Random(seed)
    writer = csv.writer(sys.stdout)
    writer.writerow(["block", "unit_id", "arm", "outcome"])
    for block in range(1, blocks + 1):
        arms = list(ARMS) * REPEATS
        rng.shuffle(arms)
        for position, arm in enumerate(arms, 1):
            writer.writerow([block, f"B{block:02d}-U{position:02d}", arm, ""])


def summarize(source, seed):
    blocks = {}
    seen = set()
    reader = csv.DictReader(source)
    if reader.fieldnames != ["block", "unit_id", "arm", "outcome"]:
        raise ValueError("Use the four columns from the allocation sheet")
    for row in reader:
        block, unit, arm = (row[k] for k in ("block", "unit_id", "arm"))
        if None in row or not block or not unit or unit in seen or arm not in ARMS:
            raise ValueError(f"Invalid allocation at line {reader.line_num}")
        outcome = float(row["outcome"])
        if not math.isfinite(outcome):
            raise ValueError(f"Non-finite outcome at line {reader.line_num}")
        blocks.setdefault(block, {}).setdefault(arm, []).append(outcome)
        seen.add(unit)
    if len(blocks) < 2:
        raise ValueError("Need at least two independent, complete blocks")
    means = []
    for block, arms in blocks.items():
        if any(len(arms.get(arm, [])) != REPEATS for arm in ARMS):
            raise ValueError(f"Incomplete or unbalanced block {block}. Retain and review missing outcomes.")
        means.append([statistics.mean(arms[arm]) for arm in ARMS])
    results = []
    for label, weights in CONTRASTS.items():
        differences = [sum(v * w for v, w in zip(row, weights)) for row in means]
        rng = random.Random(seed)
        boot = sorted(statistics.mean(rng.choices(differences, k=len(means))) for _ in range(5000))
        results.append((label, len(means), statistics.mean(differences), boot[124], boot[4874]))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    allocation = commands.add_parser("allocate")
    allocation.add_argument("--blocks", type=int, default=8)
    allocation.add_argument("--seed", type=int, required=True)
    summary = commands.add_parser("summarize")
    summary.add_argument("file", type=Path)
    summary.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()
    try:
        if args.command == "allocate":
            if args.blocks < 2:
                raise ValueError("Use at least two blocks")
            allocate(args.blocks, args.seed)
        else:
            with args.file.open(encoding="utf-8-sig", newline="") as source:
                results = summarize(source, args.seed)
            writer = csv.writer(sys.stdout)
            writer.writerow(["contrast", "blocks", "estimate", "bootstrap_low_95", "bootstrap_high_95"])
            for label, blocks, *numbers in results:
                writer.writerow([label, blocks, *(format(round(n, 9) + 0.0, ".6g") for n in numbers)])
    except (OSError, TypeError, ValueError, csv.Error) as exc:
        parser.exit(2, f"{exc}\n")
