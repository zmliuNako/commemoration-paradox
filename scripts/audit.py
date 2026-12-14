"""Offline consistency checks for the frozen pilot design and search receipts."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"


def read_table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        if not reader.fieldnames or any(None in row or None in row.values() for row in rows):
            raise ValueError(f"Malformed CSV: {path}")
        return rows


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    documents = [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md")]
    for doc in documents:
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if not link.startswith(("https://", "http://", "#")):
                require((doc.parent / link.split("#")[0]).exists(), f"Missing link {doc}: {link}")
    crossref = read_table(RESEARCH / "crossref_2026-12-14.csv")
    other = read_table(RESEARCH / "supplementary_2026-12-14.csv")
    searches = read_table(RESEARCH / "search_log.csv")
    queries = (RESEARCH / "queries.txt").read_text(encoding="utf-8").splitlines()
    require(len(queries) == 13, "Query list changed")
    expected = [(str(q), str(rank)) for q in range(1, 14) for rank in range(1, 21)]
    require([(r["query_id"], r["rank"]) for r in crossref] == expected, "Crossref ranks")
    counts = Counter(row["search_id"] for row in other)
    for row in searches:
        result = row["result"]
        count = int(result) if result.isdigit() else 0
        require(counts.pop(row["search_id"], 0) == count, f"Check search {row['search_id']}")
    require(not counts, "Unlinked search results")
    records = crossref + other
    dois = {r["doi"] for r in records if r["doi"]}
    require((len(records), len(dois)) == (417, 344), "Literature summary changed")
    require(all(d.startswith("10.") and "/" in d for d in dois), "Malformed DOI")
    templates = list((ROOT / "data/templates").glob("*.csv"))
    require(len(templates) == 10 and all(not read_table(t) for t in templates), "Check templates")
    config = json.loads((ROOT / "config/pilot.json").read_text(encoding="utf-8"))
    print(f"{len(documents)} documents, local links OK, {len(templates)} empty templates")
    print(f"{len(records)} ranked records, {len(dois)} distinct DOIs, "
          f"{len(config['lexicon'])} seed languages")


if __name__ == "__main__":
    main()
