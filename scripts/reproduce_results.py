"""Read and render the manuscript tables from their CSV files."""

import argparse
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def read_csv(filename):
    with (RESULTS / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def table_html(rows):
    """Keep numeric precision and show each panel with its own columns."""
    panels = dict.fromkeys(row.get("Panel") for row in rows)
    parts = []
    for panel in panels:
        subset = [row for row in rows if row.get("Panel") == panel]
        columns = [
            name for name in subset[0]
            if name != "Panel" and any(row[name] for row in subset)
        ]
        caption = f"<caption>{escape(panel)}</caption>" if panel else ""
        head = "".join(f'<th scope="col">{escape(col)}</th>' for col in columns)
        body = "".join(
            "<tr>" + "".join(f"<td>{escape(row[col])}</td>" for col in columns) + "</tr>"
            for row in subset
        )
        parts.append(f"<table>{caption}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>")
    return "".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="CSV file name from results/index.csv")
    args = parser.parse_args()
    filenames = {row["file"] for row in read_csv("index.csv")}
    if args.file not in filenames:
        parser.error("Select a table CSV listed in results/index.csv.")
    print(table_html(read_csv(args.file)))


if __name__ == "__main__":
    main()
