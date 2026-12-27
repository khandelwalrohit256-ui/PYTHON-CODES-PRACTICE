"""Validate and summarize synthetic student score data using the standard library."""

import argparse
import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import mean


@dataclass(frozen=True)
class Record:
    student_id: str
    group: str
    marks: float


def load_records(path: Path) -> list[Record]:
    records = []
    seen = set()
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required = {"student_id", "group", "marks"}
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise ValueError("CSV requires student_id, group and marks")
        for line, row in enumerate(reader, start=2):
            student_id = (row["student_id"] or "").strip()
            group = (row["group"] or "").strip()
            try:
                marks = float(row["marks"] or "")
            except ValueError as exc:
                raise ValueError(f"Line {line}: invalid marks") from exc
            if not student_id or not group or not isfinite(marks) or not 0 <= marks <= 100:
                raise ValueError(f"Line {line}: invalid ID, group or marks")
            if student_id in seen:
                raise ValueError(f"Line {line}: duplicate student ID")
            seen.add(student_id)
            records.append(Record(student_id, group, marks))
    if not records:
        raise ValueError("CSV has no records")
    return records


def summarize(records: list[Record]) -> dict:
    if not records:
        raise ValueError("No records to summarize")
    groups = {}
    for record in records:
        groups.setdefault(record.group, []).append(record.marks)
    scores = [record.marks for record in records]
    return {
        "count": len(scores),
        "mean": mean(scores),
        "minimum": min(scores),
        "maximum": max(scores),
        "group_means": {group: mean(values) for group, values in sorted(groups.items())},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        summary = summarize(load_records(args.csv_file))
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))
    print("Records:", summary["count"])
    print(f"Average marks: {summary['mean']:.2f}")
    print(f"Range: {summary['minimum']:.2f}–{summary['maximum']:.2f}")
    for group, average in summary["group_means"].items():
        print(f"Group {group}: {average:.2f}")


if __name__ == "__main__":
    main()
