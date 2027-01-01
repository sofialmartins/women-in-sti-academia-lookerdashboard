# Workbook inventory

The ten supplied Excel workbooks are preserved without alteration. Page numbers describe the intended final report sequence; filenames retain the original numbering. Each worksheet can serve as a separate Looker Studio source. Rows below exclude the header and entirely blank rows.

## Import conventions

- Single-row scorecards: select the desired numeric field, using MAX or an appropriate single-row aggregation; do not use Record Count.
- Long-format distributions: select the matching category dimension, sex breakdown and count metric; limit to one analytical scope. Use 100% stacked bars for within-group proportions.
- Stored decimal shares: format as Percent and aggregate only within the correct grain; do not sum precomputed ratios over groups. Percentage-point changes and mixed-unit table percentages are already scaled by 100.
- Year can be an integer or a Year date field, depending on chart needs. Preserve null and status information. Source IDs and order fields are dimensions/metadata, not substantive metrics.

## Workbooks

### [BR_P3_University_Share.xlsx](../looker_studio/BR_P3_University_Share.xlsx)
**Page(s):** 3. Two separate universes: active staff or CINE-identifiable staff. Each worksheet is a two-part distribution; never combine them.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `BR_CINE_Institutions` | 2 |
| `BR_Active_Institutions` | 2 |

### [DE_Enrollments.xlsx](../looker_studio/DE_Enrollments.xlsx)
**Page(s):** 6. One row for enrollment overview, winter semester 2023/24. Separate totals and component counts.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `DE_Enrollments` | 1 |

### [RD_Historical_2000_2023.xlsx](../looker_studio/RD_Historical_2000_2023.xlsx)
**Page(s):** 8. Annual R&D series. Filter selected_year for sparse displays; year is the time dimension, not a summable metric. PPP amounts and GDP shares need distinct axes.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `RD_Historical` | 24 |

### [Scientific_Output_2000_2024.xlsx](../looker_studio/Scientific_Output_2000_2024.xlsx)
**Page(s):** 8. Annual scientific publication estimates. Year is the time dimension; counts are approximate and should not be summed across years to represent an annual measure.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `Scientific_Output_Historical` | 25 |

### [dashboard_brazil_p2.xlsx](../looker_studio/dashboard_brazil_p2.xlsx)
**Page(s):** 2. National overview and institutional distributions; eight P2 import tables plus one university overview snapshot.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `BR_Population_Totals` | 1 |
| `BR_Institutions` | 5 |
| `BR_University_Sectors` | 2 |
| `BR_Active_Sex` | 2 |
| `BR_Active_By_Type` | 10 |
| `BR_Active_Uni_Sector` | 4 |
| `BR_CINE_STI_By_Type` | 5 |
| `BR_Uni_Coverage_By_Sector` | 2 |
| `Cópia de BR_Universities_Overvi` | 1 |

### [dashboard_brazil_p3.xlsx](../looker_studio/dashboard_brazil_p3.xlsx)
**Page(s):** 3. CINE-identifiable and STI distributions. Filter row_type and institution_type to avoid counting national totals with institutional components; separate scope for each bar.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `BR_CINE_STI_Chart` | 24 |
| `BR_CINE_Coverage` | 1 |

### [dashboard_brazil_p4.xlsx](../looker_studio/dashboard_brazil_p4.xlsx)
**Page(s):** 4. University STI; separate cuts for sector, field, race/color and special-education indicators. X2 and X4 are alternate chart layouts, not extra populations. X2 includes a total row; use component rows OR the total. Preserve NR and review small-cell disclosure.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `BR_STI_Overview` | 1 |
| `BR_STI_By_Sector` | 4 |
| `BR_STI_By_CINE_Field` | 6 |
| `BR_STI_By_Race_Color` | 12 |
| `BR_STI_Special_Status` | 6 |
| `BR_STI_Special_Category` | 8 |
| `BR_STI_Special_By_Race` | 12 |
| `BR_STI_CINE_X2` | 8 |
| `BR_STI_Special_X4` | 4 |

### [dashboard_comparative_p9.xlsx](../looker_studio/dashboard_comparative_p9.xlsx)
**Page(s):** 8–9. Comparative country context, scientific economy and female representation. Legacy filename retained. Higher_Education_Context uses 0–100 percentage values for its mixed-unit table; other shares generally use 0–1.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `Country_Context` | 2 |
| `RD_Expenditure` | 2 |
| `RD_By_Sector` | 2 |
| `Scientific_Output` | 2 |
| `Higher_Education_Context` | 9 |
| `STI_Comparative` | 2 |
| `Sources_and_Notes` | 23 |

### [dashboard_germany_p5.xlsx](../looker_studio/dashboard_germany_p5.xlsx)
**Page(s):** 5–6. German higher education, university staff and salary classifications. Filter institution_scope for DE_Employment and DE_Personnel_By_Group. Do not add national and university scopes. DE_Salary_X6 includes an overall row; do not sum it with grades.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `DE_Overview` | 1 |
| `DE_Institutions` | 6 |
| `DE_University_Sectors` | 2 |
| `DE_Employment` | 8 |
| `DE_Personnel_By_Group` | 28 |
| `DE_Professors_By_Type` | 12 |
| `DE_Salary_X6` | 18 |

### [dashboard_germany_p7.xlsx](../looker_studio/dashboard_germany_p7.xlsx)
**Page(s):** 7. National and combined-university STI figures. Filter institution_scope and scope in X7; DE_STI_Institutions includes a national aggregate alongside partial institutional counts. Retain blank counts and record_status; do not zero-fill suppressed cells.

| Worksheet | Nonblank data rows |
| --- | ---: |
| `DE_STI_Overview` | 1 |
| `DE_STI_X7` | 8 |
| `DE_STI_Institutions` | 10 |
| `DE_STI_Disclosure` | 3 |
| `DE_STI_Broad_Fields` | 4 |
| `DE_STI_Fields` | 30 |
