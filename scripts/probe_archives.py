"""Probe only six GDELT headers and one small CC-NEWS manifest, never story bodies."""
import gzip
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

STAMPS = ("20250901000000", "20250915120000", "20250930234500")
CC_URL = "https://data.commoncrawl.org/crawl-data/CC-NEWS/2025/09/warc.paths.gz"


def inspect(url, method):
    record = dict(url=url, method=method, checked_utc=datetime.now(timezone.utc).isoformat())
    request = Request(url, headers={"User-Agent": "CommemorationParadox/0.1"}, method=method)
    try:
        with urlopen(request, timeout=30) as response:
            record.update(status=response.status, length=response.headers.get("Content-Length"),
                          modified=response.headers.get("Last-Modified"))
            if method == "GET":
                compressed = response.read(65537)
                if len(compressed) > 65536:
                    raise ValueError("Unexpected manifest size")
                paths = gzip.decompress(compressed).decode("utf-8").splitlines()
                days = {path.split("/")[-1].split("-")[2][:8] for path in paths}
                record.update(sha256=hashlib.sha256(compressed).hexdigest(),
                              count=len(paths), unique=len(set(paths)), first=paths[0],
                              last=paths[-1], file_dates=sorted(days))
    except (HTTPError, URLError, TimeoutError, ValueError, OSError) as error:
        record["error"] = str(error)
    return record


def main(path):
    with Path(path).open("x", encoding="utf-8") as output:
        records = []
        for stamp in STAMPS:
            for stream in ("gkg", "translation.gkg"):
                url = f"https://data.gdeltproject.org/gdeltv2/{stamp}.{stream}.csv.zip"
                records.append(inspect(url, "HEAD"))
                time.sleep(1)
        records.append(inspect(CC_URL, "GET"))
        json.dump(records, output, indent=2, ensure_ascii=False)
        output.write("\n")
    if any(row.get("status") != 200 or "error" in row for row in records):
        raise SystemExit("Incomplete probe. Inspect the saved log.")


if __name__ == "__main__":
    main(sys.argv[1])
