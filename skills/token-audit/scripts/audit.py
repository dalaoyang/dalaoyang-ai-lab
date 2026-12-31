"""Summarize one chronological, sanitized CSV of per-call token deltas."""
import argparse
import csv
import json


def summarize(stream):
    rows = csv.DictReader(stream)
    if rows.fieldnames != ["call", "session", "input", "cached", "output"]:
        raise ValueError("expected header: call,session,input,cached,output")
    calls, sessions = set(), set()
    cached = uncached = output = first = 0
    for line, row in enumerate(rows, 2):
        if None in row or not all(row.values()):
            raise ValueError(f"row {line}: missing or extra field")
        call, session = row["call"].strip(), row["session"].strip()
        if not call or not session or call in calls:
            raise ValueError(f"row {line}: empty identifier or duplicate call")
        fields = [row[key].strip() for key in ("input", "cached", "output")]
        if not all(value.isdecimal() for value in fields):
            raise ValueError(f"row {line}: expected nonnegative integer counts")
        total, hits, generated = map(int, fields)
        if hits > total:
            raise ValueError(f"row {line}: cached exceeds input")
        calls.add(call)
        if session not in sessions:
            first += total - hits
            sessions.add(session)
        cached += hits
        uncached += total - hits
        output += generated
    if not calls:
        raise ValueError("no calls")
    return dict(calls=len(calls), sessions=len(sessions), cached_input=cached,
                uncached_input=uncached, output=output, first_uncached=first,
                first_share_pct=round(100 * first / uncached, 2) if uncached else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(summarize(stream), indent=2))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
