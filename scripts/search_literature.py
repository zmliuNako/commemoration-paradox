"""Save a ranked Crossref title screening log. Does not fetch news or full text."""
import csv
import json
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]


def search(query):
    params = urlencode({"query.title": query, "rows": 20, "select": "DOI,title,published"})
    url = "https://api.crossref.org/works?" + params
    request = Request(url, headers={"User-Agent": "CommemorationParadox/0.1 (academic scoping review)"})
    for retry in range(5):
        try:
            with urlopen(request, timeout=60) as response:
                return json.load(response)["message"]["items"]
        except (URLError, TimeoutError) as error:
            if retry == 4 or (isinstance(error, HTTPError) and error.code not in (429, 502, 503, 504)):
                raise
            delay = int(getattr(error, "headers", {}).get("Retry-After", "0"))
            time.sleep(max(delay, 10 * 2**retry))


def main(path, start=1):
    queries = (ROOT / "research/queries.txt").read_text(encoding="utf-8").splitlines()
    with Path(path).open("x", encoding="utf-8", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["query_id", "rank", "doi", "year", "title"])
        for number, query in enumerate(queries[start-1:], start):
            items = search(query)
            for rank, item in enumerate(items, 1):
                year = item.get("published", {}).get("date-parts", [[""]])[0][0]
                title = " ".join(" ".join(item.get("title", [])).split())
                writer.writerow([number, rank, item["DOI"].lower(), year, title])
            output.flush()
            print(number, len(items), flush=True)
            time.sleep(2)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1)
