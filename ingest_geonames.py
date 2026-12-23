import csv
import hashlib
import io
import logging
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
import requests
import yaml

from manifest_rows import count_rows
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
MANIFEST = RAW / "MANIFEST.csv"
FIELDS = ["file", "source_url", "retrieved_at_utc", "sha256", "rows", "notes"]
logging.Formatter.converter = time.gmtime
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)sZ %(levelname)s %(message)s",
    handlers=[logging.FileHandler(ROOT / "logs" / "pipeline.log", encoding="utf-8"),
              logging.StreamHandler()],
)
def download(url, path, cfg):
    for attempt in range(1, cfg["retries"] + 1):
        try:
            r = requests.get(url, headers={"User-Agent": cfg["user_agent"]},
                             timeout=cfg["timeout_seconds"])
            r.raise_for_status()
            part = path.with_name(path.name + ".part")
            part.write_bytes(r.content)
            part.rename(path)
            return
        except requests.RequestException as e:
            logging.warning("attempt %s failed for %s: %s", attempt, url, e)
            if attempt == cfg["retries"]:
                raise
            time.sleep(2 ** attempt)
def in_manifest(name):
    if not MANIFEST.exists():
        return False
    with MANIFEST.open(encoding="utf-8", newline="") as f:
        return any(row["file"] == name for row in csv.DictReader(f))
def fetch(url, stem, suffix, cfg, notes):
    cached = sorted(RAW.glob(f"{stem}_*{suffix}"))
    if cached:
        path = cached[-1]
        logging.info("using cached %s", path.name)
    else:
        path = RAW / f"{stem}_{datetime.now(timezone.utc):%Y%m%d}{suffix}"
        download(url, path, cfg)
        logging.info("downloaded %s", path.name)
    if in_manifest(path.name):
        return
    data = path.read_bytes()
    rows = count_rows(path)
    new = not MANIFEST.exists()
    with MANIFEST.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        retrieved = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
        w.writerow({"file": path.name, "source_url": url,
                    "retrieved_at_utc": retrieved.isoformat(timespec="seconds"),
                    "sha256": hashlib.sha256(data).hexdigest(),
                    "rows": rows, "notes": notes})
    logging.info("manifest: %s rows=%s", path.name, rows)
def main():
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8-sig"))
    g = cfg["geonames"]
    fetch(g["data_url"], "geonames_EG", ".zip", cfg, "GeoNames Egypt dump")
    fetch(g["readme_url"], "geonames_readme", ".txt", cfg, "column definitions")
if __name__ == "__main__":
    main()
