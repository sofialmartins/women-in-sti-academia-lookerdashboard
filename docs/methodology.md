# Data sources and methodological notes

The dashboard is a descriptive research dissemination product. The main reference year is 2023; publication years and reference years are not interchangeable. This documentation follows the supplied workbook snapshots, not a fresh extraction from the underlying statistical agencies.

## Sources

| Institution | Dataset / publication | Locator |
| --- | --- | --- |
| INEP | Higher Education Census 2023; SEDAP+ aggregate query results | [SEDAP+](https://plataformasedap.inep.gov.br/); [census results and technical documentation](https://www.gov.br/inep/pt-br/areas-de-atuacao/pesquisas-estatisticas-e-indicadores/censo-da-educacao-superior/resultados) |
| INEP | Manual for CINE Brasil (2019) | [Manual, 3rd version](https://download.inep.gov.br/pesquisas_estatisticas_indicadores_educacionais/cinebrasil/manuais/manual_cine_brasil_3_versao.pdf) |
| Destatis | Higher education personnel, 2023 | [Statistischer Bericht – Hochschulpersonal](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bildung-Forschung-Kultur/Hochschulen/Publikationen/Downloads-Hochschulen/statistischer-bericht-hochschulpersonal-2110440237005.html), tables 21341-0001, 21341-09, 21341-05, 21341-12 |
| Destatis | Higher education institutions and enrollments, winter semester 2023/24 | [Institutional types](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bildung-Forschung-Kultur/Hochschulen/Tabellen/hochschulen-hochschularten.html); [Student counts](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bildung-Forschung-Kultur/Hochschulen/Tabellen/studierende-insgesamt-bundeslaender.html) |
| BMFTR | Higher education institutions by ownership | [Table 2.5.1](https://www.datenportal.bmftr.bund.de/portal/de/Tabelle-2.5.1.html) |
| IBGE | Population projections, 2024 revision; 2023 territorial area | [Population](https://anuario.ibge.gov.br/images/aeb/2024/s2/2_pdf/s2t1302.pdf); [territorial area (p. 13)](https://www.ibge.gov.br/biblioteca/visualizacao/livros/liv102152.pdf) |
| Destatis | Population (2022 census basis) and territorial area, 2023 | [Population](https://www.destatis.de/EN/Themes/Society-Environment/Population/Current-Population/Tables/census-sex-and-citizenship-2023-basis-2022.html); [GENESIS 11111-0001](https://genesis.destatis.de/datenbank/online/statistic/11111/table/11111-0001) |
| MCTI | Indicadores Nacionais de Ciência, Tecnologia e Inovação 2025 | [Report](https://repositorio.mcti.gov.br/handle/mctic/7702), tables 7.1–7.6 and 7.10 |

See the worksheet `Sources_and_Notes` in the comparative workbook for detailed locators, publication years and indicator definitions. Source identifiers and file/table/query references are also retained in the national worksheets. Links are source locators, not a claim of live verification of every statistic.

## Reference populations

| Population | Brazil | Germany |
| --- | ---: | ---: |
| All HEIs — active docentes / main-occupation Professoren | 368,290 | 51,873 |
| Universities — institutional overview | 195,396 | 26,325 |
| All HEIs — field-specific reference population | 356,741 | 51,873 |
| All HEIs — selected STI fields | 97,703 | 16,778 |
| Universities — field-specific analytical population | 187,826 | 26,855 |
| Universities — selected STI fields | 52,432 | 7,606 |
| Female share within university field-specific reference population | 47.66% | 29.26% |
| Female share within university STI population | 34.39% | 17.22% |
| STI share of university field-specific population | 27.92% | 28.32% |

### Brazil

Active teaching staff are counted using distinct masked person identifiers within each defined SEDAP+ query/group. Field assignment is indirect, through links to courses with an identifiable CINE Brasil classification; it does not measure academic training or research specialization. The national field-specific analysis excludes active records without this identifiable classification. University STI counts refer to the selected disciplinary scope, not every possible definition of STI.

The university proportion of all active staff is 195,396 / 368,290 (53.05%); among CINE-identifiable staff it is 187,826 / 356,741 (52.65%). The university proportion of nationwide STI staff is 52,432 / 97,703 (53.66%). These are different from the university STI share of its own analytical population (27.92%). See [P2 methods](dashboard_brazil_p2.md) for source-query distinctions and the institution ownership mapping.

### Germany

Wissenschaftliches und künstlerisches Personal includes main-occupation (hauptberuflich) and secondary-occupation (nebenberuflich) personnel. Professoren is a particular category, not synonymous with all academic personnel. The general university overview uses 26,325 Professoren; the field-level table 21341-12 combines universities, pedagogical HEIs and theological HEIs, so the field-specific denominator increases to 26,855. The selected STI domains are mapped using the German Fächersystematik and the dissertation's disciplinary criteria.

Institutional STI counts are incomplete where the source uses "." for unknown or statistically confidential values. The published institutional sums (14,403) are below the national aggregate (16,778) by 2,375; this does not establish actual zero counts for institutions without reported values. Do not infer withheld values. Broad-field and detailed-field tables may also contain incomplete cells. Salary grades describe classified positions, not individual pay or a measured gender wage gap.

## Comparability and intersectional limitations

- The Brazilian professional category is broader than the German Professoren category; comparisons describe the defined national populations rather than harmonized occupational counts.
- National classification systems differ. The chosen CINE and German disciplinary categories operationalize STI for this research rather than defining an exhaustive universal STI population.
- Sex categories reflect the source's statistical classification, not gender identity. In Germany, additional categories may be assigned to female or male categories for statistical confidentiality.
- The Brazilian data permit selected intersections of recorded sex with race/color, disability, TGD/autism and giftedness. Comparable variables were not available in the German professor tables used. Missing, unavailable and suppressed values are not zeros; preserve record-status fields and do not infer identities.
- The 45–55% numerical parity interval adapts the [UNESCO benchmark for researchers](https://www.unesco.org/reports/science/2021/en/dataviz/share-women-researchers-radial) as a descriptive reference for the populations studied; it does not establish substantive gender equality.

## Scientific economy

The demographic indicators use a common reference year but different population reference dates (1 July in Brazil and 31 December in Germany). R&D expenditure in PPP is in billions of current US dollars, not constant-dollar real growth. R&D intensity is expenditure divided by GDP. Sector shares describe institutional expenditure rather than necessarily its funding source; the other-sectors share is a residual. The scientific articles series from MCTI (table 7.10, SJR/SCImago) uses approximate counts converted from thousands. Changes reflect database coverage as well as publication activity; publication volume is not a measure of quality or causal research productivity.

## Publication and interpretation

The source-specific permission review is essential before redistribution, particularly for small counts and status combinations in the Brazilian intersectional worksheets. Checksums establish file identity, not disclosure clearance. The dashboard situates gender inequalities in institutional and socioeconomic contexts; descriptive differences do not establish causal explanations.
