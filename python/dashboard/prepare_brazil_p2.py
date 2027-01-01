"""Prepare P2 (Brazil: Higher Education) from the bundled audited aggregates.

Run from the repository root: python python/dashboard/prepare_brazil_p2.py
Optional: --import-dir PATH exports all eight Google Sheets import tables.
No original aggregate is modified; existing outputs with different bytes are rejected.
"""
from pathlib import Path
import argparse
import csv
import io

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/brazil/aggregated"
DEST = ROOT / "data/dashboard/brazil"

def read(name):
    with (SOURCE / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def table(name, rows):
    if not rows:
        raise ValueError(f"Empty table: {name}")
    return rows

def write(path, rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    content = stream.getvalue().encode("utf-8")
    if path.exists() and path.read_bytes() != content:
        raise ValueError(f"Refusing to replace differing output: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)

def require(condition, message):
    if not condition:
        raise ValueError(message)

def unique(rows, fields):
    keys = [tuple(r[k] for k in fields) for r in rows]
    require(len(keys) == len(set(keys)), f"Duplicate key: {fields}")

def total(rows, field):
    return sum(int(r[field]) for r in rows)

def prepare():
    src = {
        "BR_Institutions": "institutions_by_type",
        "BR_University_Sectors": "universities_by_sector",
        "BR_Active_Sex": "active_professors_by_sex",
        "BR_Active_By_Type": "active_professors_by_institution_type_and_sex",
        "BR_Active_Uni_Sector": "active_university_professors_by_sector_and_sex",
    }
    out = {k: read(v) for k, v in src.items()}
    populations = read("professor_population_totals")
    g05 = read("g05_professors_by_institution_type_and_sex")
    linked_sector = read("course_linked_university_professors_by_sector")
    linked_sex = read("course_linked_university_professors_by_sex")
    for rows in [*out.values(), populations, g05, linked_sector, linked_sex]:
        require({r["year"] for r in rows} == {"2023"}, "Unexpected reference year")
    keys = {
        "BR_Institutions": ("year", "institution_type_code"),
        "BR_University_Sectors": ("year", "sector"),
        "BR_Active_Sex": ("year", "sex"),
        "BR_Active_By_Type": ("year", "institution_type_code", "sex"),
        "BR_Active_Uni_Sector": ("year", "sector", "sex"),
    }
    for name, fields in keys.items():
        unique(out[name], fields)
    unique(populations, ("year", "population"))
    unique(g05, ("year", "scope", "category"))
    unique(linked_sector, ("year", "sector"))
    unique(linked_sex, ("year", "sex"))
    p = {r["population"]: int(r["professor_count"]) for r in populations}
    require(len(p) == 6, "Unexpected population scopes")
    require(total(out["BR_Institutions"], "institution_count") == 2580, "Institution total mismatch")
    require(total(out["BR_University_Sectors"], "institution_count") == 205, "Sector institution total mismatch")
    require(total(out["BR_Active_Sex"], "professor_count") == p["active_professors_all_institutions"], "Active sex total mismatch")
    require(total(out["BR_Active_By_Type"], "professor_count") == p["active_professors_all_institutions"], "Institution active total mismatch")
    require(total(out["BR_Active_Uni_Sector"], "professor_count") == p["active_university_professors"], "University sector total mismatch")
    require(total([r for r in out["BR_Active_By_Type"] if r["institution_type"] == "Universities"], "professor_count") == p["active_university_professors"], "University type total mismatch")
    require(total(linked_sector, "professor_count") == total(linked_sex, "professor_count") == p["active_course_linked_university_professors"], "Course-linked totals mismatch")

    # Each population is a distinct measure, not an additive category.
    out["BR_Population_Totals"] = [{"year": "2023", **p, "source_id": "BR_CENSUS_2023",
        "source_queries": "; ".join("Q" + r["source_query"] for r in populations)}]

    # Keep nested CINE and STI scopes in separate columns to avoid adding scopes.
    scope = {(r["category"], r["scope"]): r for r in g05}
    types = [r["institution_type"] for r in out["BR_Institutions"]]
    out["BR_CINE_STI_By_Type"] = []
    for category in types:
        cine, sti = scope[(category, "all_fields")], scope[(category, "selected_sti_fields")]
        row = {"year": "2023", "institution_type": category,
            "cine_female_count": int(cine["female_count"]), "cine_male_count": int(cine["male_count"]),
            "sti_female_count": int(sti["female_count"]), "sti_male_count": int(sti["male_count"]),
            "source_id": "BR_CENSUS_2023", "cine_source_query": "31", "sti_source_query": "29"}
        require(row["sti_female_count"] <= row["cine_female_count"] and row["sti_male_count"] <= row["cine_male_count"], "STI exceeds CINE reference")
        out["BR_CINE_STI_By_Type"].append(row)
    cine_all = sum(r["cine_female_count"] + r["cine_male_count"] for r in out["BR_CINE_STI_By_Type"])
    require(cine_all == p["active_cine_identifiable_professors_all_institutions"], "CINE type total mismatch")
    uni = out["BR_CINE_STI_By_Type"][0]
    require(uni["institution_type"] == "Universities", "University ordering mismatch")
    require(uni["cine_female_count"] + uni["cine_male_count"] == p["active_course_linked_university_professors"], "CINE university mismatch")
    require(uni["sti_female_count"] + uni["sti_male_count"] == p["active_sti_university_professors"], "STI university mismatch")

    # Sector-level CINE coverage only; no fabricated joint sex-by-sector table.
    out["BR_Uni_Coverage_By_Sector"] = []
    for link in linked_sector:
        sector = link["sector"]
        active = total([r for r in out["BR_Active_Uni_Sector"] if r["sector"] == sector], "professor_count")
        linked = int(link["professor_count"])
        require(linked <= active, "Course-linked exceeds active count")
        out["BR_Uni_Coverage_By_Sector"].append({"year": "2023", "sector": sector,
            "active_count": active, "course_linked_count": linked,
            "source_id": "BR_CENSUS_2023", "active_source_query": "15", "course_linked_source_query": "21"})
    return out, src

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--import-dir", type=Path, help="Optional folder for all eight import CSVs")
    args = parser.parse_args()
    out, src = prepare()
    for name, rows in out.items():
        write(DEST / (name.lower() + ".csv"), rows)
        if args.import_dir:
            write(args.import_dir / (name + ".csv"), rows)
    print("Validated P2 datasets:", ", ".join(out))

if __name__ == "__main__":
    main()
