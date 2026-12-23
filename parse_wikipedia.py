import re
import pandas as pd
from bs4 import BeautifulSoup
from clean_geonames import latest, normalize_arabic, save
def clean(cell):
    for sup in cell.find_all("sup"):
        sup.decompose()
    return " ".join(cell.get_text(" ", strip=True).split())
def main():
    html = latest("wikipedia_cities_*.html").read_text(encoding="utf-8")
    table = BeautifulSoup(html, "html.parser").select_one("table.wikitable")
    data_rows = table.find_all("tr")[1:]
    good, bad = [], []
    for number, row in enumerate(data_rows, start=1):
        cells = [clean(c) for c in row.find_all(["th", "td"])]
        if len(cells) < 6 or not cells[1] or not cells[2]:
            bad.append({"row_number": number, "raw_text": " | ".join(cells),
                        "reject_reason": "missing cells or name"})
            continue
        digits = re.sub(r"[,\s]", "", cells[5])
        good.append({
            "wiki_id": number,
            "english_name": cells[1].replace("*", "").strip(),
            "arabic_name": cells[2].replace("*", "").strip(),
            "arabic_normalized": normalize_arabic(cells[2].replace("*", "")),
            "governorate": cells[3].replace("*", "").strip(),
            "area_code": cells[4],
            "population_raw": cells[5],
            "population": int(digits) if digits.isdigit() else None,
        })
    df = pd.DataFrame(good)
    df["population"] = df["population"].astype("Int64")
    save(df, "interim", "wikipedia_places.csv")
    save(pd.DataFrame(bad, columns=["row_number", "raw_text", "reject_reason"]),
         "rejected", "wikipedia_rejected.csv")
    print("raw:", len(data_rows))
    print("kept:", len(good))
    print("rejected:", len(bad))
    print("reconciled:", len(data_rows) == len(good) + len(bad))
    print("missing population:", int(df["population"].isna().sum()))
    print("duplicate english names:", int(df["english_name"].duplicated().sum()))
if __name__ == "__main__":
    main()
