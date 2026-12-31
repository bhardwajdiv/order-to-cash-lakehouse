"""Split the monthly events file into one compressed CSV per day.

Usage:
    python split_by_day.py 2019-Oct.csv OUTPUT_FOLDER --days 7

Accepts .csv, .csv.gz, or a .zip containing one CSV. The file is read one line
at a time, so memory use stays small whatever its size.
"""

import argparse
import gzip
import io
import zipfile
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def open_source(path):
    """Open a .csv, .csv.gz or single-CSV .zip as text."""
    if path.suffix == ".zip":
        with zipfile.ZipFile(path) as archive:
            names = [n for n in archive.namelist() if n.endswith(".csv")]
            if len(names) != 1:
                raise SystemExit(f"Expected one CSV in {path}, found: {names}")
            with archive.open(names[0]) as raw:
                yield io.TextIOWrapper(raw, encoding="utf-8", newline="")
    elif path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8", newline="") as source:
            yield source
    else:
        with open(path, encoding="utf-8", newline="") as source:
            yield source


def split(source_path, output_dir, days):
    """Write rows dated on days 1..days of the month; return rows per date."""
    output_dir.mkdir(parents=True, exist_ok=True)
    writers = {}
    counts = {}
    try:
        with open_source(source_path) as source:
            header = next(source)
            if not header.startswith("event_time,"):
                raise SystemExit(f"Unexpected header: {header.strip()}")
            for line in source:
                date = line[:10]  # event_time starts with YYYY-MM-DD
                if int(date[8:10]) > days:
                    continue
                if date not in writers:
                    target = output_dir / f"events_{date}.csv.gz"
                    writers[date] = gzip.open(
                        target, "wt", encoding="utf-8", newline="", compresslevel=5
                    )
                    writers[date].write(header)
                    counts[date] = 0
                writers[date].write(line)
                counts[date] += 1
    finally:
        for writer in writers.values():
            writer.close()
    return counts


def main():
    parser = argparse.ArgumentParser(description="Split monthly events by day.")
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--days", type=int, default=7)
    args = parser.parse_args()

    counts = split(args.source, args.output, args.days)
    for date in sorted(counts):
        print(f"{date}  {counts[date]:>12,} rows")
    print(f"Total       {sum(counts.values()):>12,} rows")


if __name__ == "__main__":
    main()
