"""Calculate per-record measurements from a UTF-8 CSV, writing results to stdout."""
import argparse
import csv
import io
import math
from pathlib import Path
import sys

FIELDS = ['start_mean_mm', 'end_mean_mm', 'injured_plugs', 'inspected_plugs', 'passes']
METRICS = ['height_gain_mm', 'injury_pct', 'delivered_passes']


def calculate(values):
    start, end, injured, inspected, passes = values
    if min(values) < 0 or inspected <= 0 or injured > inspected:
        raise ValueError("Invalid tray measurements or counts")
    if not all(count.is_integer() for count in (injured, inspected, passes)):
        raise ValueError("Plug and pass counts must be integers")
    return end - start, 100 * injured / inspected, passes


def analyze(source):
    reader = csv.DictReader(source)
    required = ["record_id", *FIELDS]
    if reader.fieldnames != required:
        raise ValueError(f"Expected header: {','.join(required)}")
    output = io.StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(["record_id", *METRICS])
    seen = set()
    for row in reader:
        try:
            record = row["record_id"].strip()
            if None in row or not record or record in seen:
                raise ValueError("Extra column, empty ID or duplicate ID")
            values = [float(row[key]) for key in FIELDS]
            if not all(math.isfinite(value) for value in values):
                raise ValueError("All measurements must be finite")
            results = calculate(values)
            if not all(math.isfinite(value) for value in results):
                raise ValueError("Calculated value is out of range")
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError(f"Line {reader.line_num}: {exc}") from exc
        writer.writerow([record, *(format(value, ".10g") for value in results)])
        seen.add(record)
    if not seen:
        raise ValueError("Expected at least one measurement")
    return output.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()
    try:
        with args.csv_path.open(encoding="utf-8-sig", newline="") as source:
            sys.stdout.write(analyze(source))
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"{exc}\n")
