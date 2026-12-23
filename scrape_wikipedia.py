import time
from urllib.robotparser import RobotFileParser
import yaml
from bs4 import BeautifulSoup
from ingest_geonames import ROOT, fetch
def main():
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8-sig"))
    w = cfg["wikipedia"]
    raw = ROOT / "data" / "raw"
    fetch(w["robots_url"], "wikipedia_robots", ".txt", cfg, "robots.txt check")
    rules = RobotFileParser()
    rules.parse(sorted(raw.glob("wikipedia_robots_*.txt"))[-1].read_text(encoding="utf-8").splitlines())
    if not rules.can_fetch(cfg["user_agent"], w["page_url"]):
        raise SystemExit("robots.txt does not allow this page")
    time.sleep(1)
    fetch(w["page_url"], "wikipedia_cities", ".html", cfg, "cities and towns page, CC BY-SA")
    html = sorted(raw.glob("wikipedia_cities_*.html"))[-1].read_text(encoding="utf-8")
    tables = BeautifulSoup(html, "html.parser").select("table.wikitable")
    print("tables:", len(tables))
    for i, table in enumerate(tables):
        rows = table.find_all("tr")
        print(f"--- table {i}: {len(rows)} rows ---")
        for row in rows[:4]:
            print(" | ".join(c.get_text(" ", strip=True) for c in row.find_all(["th", "td"])))
if __name__ == "__main__":
    main()
