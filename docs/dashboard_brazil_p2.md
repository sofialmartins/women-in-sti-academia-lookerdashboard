# Dashboard P2 — Brazil: Higher Education

Reference year: 2023. Sources: Inep Higher Education Census, SEDAP+ aggregate query exports (BR_CENSUS_2023, research access 2026). Only released and reusable results may be published. Review release conditions before public sharing.

## Reproduce

Run from the root of this standalone dashboard repository. The nine required upstream aggregate CSVs are bundled unchanged under data/brazil/aggregated; no separate clone or database access is required.

```bash
python python/dashboard/prepare_brazil_p2.py
python python/dashboard/prepare_brazil_p2.py --import-dir dashboard_import
```

The first command writes all eight dashboard-ready CSVs under data/dashboard/brazil. Five tables directly reuse the upstream data; three are derived. The second also exports the eight CSVs with worksheet-style names for Google Sheets; this optional import directory is a deployment copy and need not be committed. The included workbook in looker_studio/ is the corresponding ready-to-import snapshot; rerunning Python regenerates the CSVs, not the XLSX. No original aggregate is changed. Differing existing outputs are rejected.

## Data sources and chart configuration

| Google Sheets tab | Upstream input or generated CSV | Intended view |
|---|---|---|
| BR_Institutions | data/brazil/aggregated/institutions_by_type.csv (Q07) | Institution count by organization; SUM(institution_count) for the national total |
| BR_University_Sectors | data/brazil/aggregated/universities_by_sector.csv (Q11–12) | Universities by sector; SUM(institution_count) |
| BR_Active_Sex | data/brazil/aggregated/active_professors_by_sex.csv (Q04) | National active teaching staff by recorded sex |
| BR_Active_By_Type | data/brazil/aggregated/active_professors_by_institution_type_and_sex.csv (Q06) | Active staff by institution type and sex; institution type selector |
| BR_Active_Uni_Sector | data/brazil/aggregated/active_university_professors_by_sector_and_sex.csv (Q15) | University staff by sector and recorded sex; sector selector |
| BR_Population_Totals | data/dashboard/brazil/br_population_totals.csv (Q01,03,10,30,20,17) | Individually defined headline counts; one row per year, separate metrics. Never sum across population columns. |
| BR_CINE_STI_By_Type | data/dashboard/brazil/br_cine_sti_by_type.csv (G05, Q31 and Q29) | CINE-identifiable vs selected STI fields by type and sex; corresponding counts are in separate columns |
| BR_Uni_Coverage_By_Sector | data/dashboard/brazil/br_uni_coverage_by_sector.csv (Q15, Q21) | Active vs course-linked university staff by sector; no sex-specific coverage data at this joint grain |

## Modeling notes

Each data tab starts at row 1, with one header row, and contains no appended totals or unrelated text. Counts and year are numeric; institutional codes and source query IDs are identifiers. Use metrics such as SUM(professor_count) only on the specific compatible cut and reference year. Although the available Brazilian totals reconcile across groups, distinct masked person identifiers are counted within each query/group; do not assume additivity for other years or newly queried groupings.

For sex distributions, use sex as the chart breakdown and the count as metric. To show the female share for a selected sector, set the sector filter on the chart; calculate the female count over the sum of female and male counts in that same sector. Do not apply a sex-only filter to the ratio denominator. Do not combine independent cuts to manufacture a sex-by-sector-by-field profile.

For G05, the all-fields reference population is CINE-identifiable active staff, not all active staff. The university counts are 187,826 (CINE-identifiable/course-linked reference) and 52,432 (selected STI). Q20 and Q31 match for the university reference in the supplied audit, but their definitions differ; Q20–21 use course linkage, while Q31 explicitly restricts nonempty CINE. Coverage by sector uses the Q21 course-linked counts and Q15 active counts; it is not jointly disaggregated by sex.

For the ratio of university active staff to all active staff, use the separately validated national and university counts; for the share of university institutions, use the category count divided by the Q07 total. Keep the selected SEDAP+ public/private institutional classification (113/92); the published Inep table instead gives 116/89 and is documented in the companion research repository, women-in-sti-academia.

All eight dashboard CSVs are in data/dashboard/brazil, named after the corresponding worksheet in lowercase. The existing aggregate count fields are not altered. All new CSVs are derived from those inputs. The script checks key uniqueness, year, population reconciliations and nested counts; release status remains a researcher responsibility.
