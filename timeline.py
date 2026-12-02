"""Normalize incident worksheet timestamps and export a reviewable CSV."""

import argparse
import csv
from datetime import datetime, timezone
from pathlib import Path
import sys


FIELDS = ('event_id', 'timestamp', 'kind', 'summary')


def normalize(lines):
    reader = csv.DictReader(lines, strict=True)
    if not reader.fieldnames or set(reader.fieldnames) != set(FIELDS) or len(reader.fieldnames) != len(FIELDS):
        raise ValueError(f'expected columns: {", ".join(FIELDS)}')
    rows = []
    seen = set()
    for row in reader:
        try:
            if None in row or any(not row[field] or not row[field].strip() for field in FIELDS):
                raise ValueError('expected one nonempty value per column')
            timestamp = datetime.fromisoformat(row['timestamp'].replace('Z', '+00:00'))
            if timestamp.tzinfo is None or row['kind'] not in {'observation', 'hypothesis'}:
                raise ValueError('expected a timezone and a valid evidence kind')
            if row['event_id'] in seen:
                raise ValueError('duplicate event ID')
            seen.add(row['event_id'])
            rows.append((timestamp.astimezone(timezone.utc), row))
        except (ValueError, OverflowError) as error:
            raise ValueError(f'CSV row {reader.line_num}: {error}') from error
    return sorted(rows, key=lambda pair: (pair[0], pair[1]['event_id']))


def spreadsheet_text(value):
    if value.startswith(('\t', '\r', '\n')) or value.lstrip().startswith(('=', '+', '-', '@')):
        return "'" + value
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--kind', choices=('observation', 'hypothesis'))
    args = parser.parse_args()
    try:
        with args.input.open(encoding='utf-8-sig', newline='') as source:
            rows = normalize(source)
        writer = csv.DictWriter(sys.stdout, fieldnames=FIELDS, lineterminator='\n')
        writer.writeheader()
        for timestamp, row in rows:
            if args.kind is not None and row['kind'] != args.kind:
                continue
            writer.writerow({**{key: spreadsheet_text(value) for key, value in row.items()},
                             'timestamp': timestamp.isoformat()})
    except (OSError, ValueError, csv.Error) as error:
        print(f'incident-timeline: {error}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
