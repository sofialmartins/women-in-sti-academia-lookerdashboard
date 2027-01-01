# Women in Academia: Gender Inequalities in Science, Technology and Innovation — Brazil & Germany (2023)

**A comparative analysis of gender inequalities in higher education**

An interactive dashboard developed by **Sofia Lopes Martins** as part of her master's research in Political Science at the University of São Paulo (USP), Department of Political Science (DCP/FFLCH).

The research examines gender inequalities in Science, Technology and Innovation (STI), with particular attention to women professors in Brazilian and German universities. Grounded in feminist scholarship, Science and Technology Studies (STS) and an intersectional and Data Feminist perspective, the project treats science as a social practice embedded in political, economic, institutional and cultural contexts.

Although the broader research is predominantly qualitative, this dashboard provides a descriptive statistical overview of higher education, academic hierarchies, disciplinary inequalities and the socioeconomic contexts in which scientific activity takes place. It is not a causal analysis.

**Status:** Dashboard and supporting documentation prepared for review (January 2027).

## Explore the dashboard

- [Open the interactive dashboard in Looker Studio](https://datastudio.google.com/reporting/f6ba6d52-9e59-4550-bac1-2e9a3725957e)
- [View the PDF snapshot (1 January 2027)](dashboard/women-in-sti-academia-2027-01-01.pdf)

The PDF is a static snapshot of the 10-page report. The interactive report is hosted separately; access depends on its sharing settings.

| Page | Theme |
| --- | --- |
| 1 | Introduction |
| 2 | Brazil — Higher Education |
| 3 | Brazil — Defining the Analytical Population |
| 4 | Brazil — STI in Universities |
| 5 | Germany — Higher Education |
| 6 | Germany — Universities and Academic Hierarchies |
| 7 | Germany — Professors in STI |
| 8 | Brazil and Germany — Scientific Economy |
| 9 | Brazil and Germany — Comparative Perspective |
| 10 | Data Sources and Methodology |

**Reference year:** 2023, with historical R&D indicators for 2000–2023 and scientific publications for 2000–2024. German institutional and enrollment figures refer to the winter semester 2023/24.

## Repository contents

```text
women-in-sti-dashboard/
├── dashboard/                 # PDF snapshot of the 10-page report
├── data/
│   ├── brazil/aggregated/       # 9 upstream aggregate CSVs
│   └── dashboard/brazil/       # 8 reproducible P2 CSVs
├── docs/
│   ├── dashboard_brazil_p2.md  # P2 transformation and chart guidance
│   ├── workbook_inventory.md   # All import workbooks, worksheets and roles
│   ├── methodology.md          # Sources, populations and limitations
│   ├── upstream_inputs.md      # P2 input provenance and SHA-256
│   └── workbook_checksums.sha256
├── looker_studio/              # 10 workbook snapshots for Google Sheets
├── python/dashboard/
│   └── prepare_brazil_p2.py    # P2 validation and data preparation
├── .gitignore
└── README.md
```

The dashboard repository is a companion to the research repository, `women-in-sti-academia`. Upstream aggregate inputs and dashboard-ready data are kept separate to support traceability. The original workbook names have been retained, including legacy page-number suffixes.

## Using the data

### Looker Studio

1. Upload the relevant workbook from [looker_studio/](looker_studio/) to Google Drive and convert it to Google Sheets.
2. Connect the appropriate worksheet as a separate Looker Studio data source.
3. Use the [workbook inventory](docs/workbook_inventory.md) to select the correct analytical population, chart dimensions and metrics.
4. Keep precomputed shares as proportions (format as percentages), and do not sum rows from overlapping scopes or append totals to their component rows.

The workbook snapshots are not a Looker Studio report definition. They allow the data sources to be reconstructed, but the report's layouts, settings and connections are not automatically regenerated.

### Reproducing the Brazilian P2 CSVs

From the repository root, run using Python 3 (standard library only):

```bash
python python/dashboard/prepare_brazil_p2.py
```

The script validates the nine bundled inputs and generates the eight P2 CSVs, refusing to overwrite different existing bytes. It does not regenerate the Excel workbooks or the other dashboard modules. Those are preserved research snapshots.

See [P2 data preparation](docs/dashboard_brazil_p2.md), [upstream provenance](docs/upstream_inputs.md), and [workbook checksums](docs/workbook_checksums.sha256).

## Data sources and methodological notes

The analysis draws on INEP's Higher Education Census (SEDAP+), Destatis higher education statistics, IBGE population and territorial data, BMFTR statistical tables, and MCTI's national STI indicators.

**Statistical comparability is constructed, not assumed.** The Brazilian category of docentes and the German category of Professoren are not equivalent. The field-specific analytical populations also differ from their respective general populations. See [sources and methodology](docs/methodology.md) for denominators, classification systems, missing records and interpretive limitations.

## Publication and reuse

This is a review copy, not a certification of publication clearance. Before making the GitHub repository or Looker Studio report public:

- Confirm that each SEDAP+ aggregate result and associated metadata is authorized for redistribution, especially small-cell intersectional data.
- Verify source attribution and applicable reuse conditions, including permission for redistribution of workbook snapshots. Do not disclose protected microdata, confidential cells or unreleased results.
- Confirm that the interactive report link is accessible to the intended audience and that the included PDF is cleared for public distribution.
- Decide on code/data licensing separately, respecting third-party data conditions. No blanket license is asserted.

A private repository is not a substitute for release authorization.

## AI use disclosure

ChatGPT (OpenAI) assisted with spreadsheet organization, scripting, data consistency checks, Looker Studio configuration guidance and documentation. Research design, data selection, interpretation, methodological decisions, final validation and publication responsibility remain with the author.

## Related Repository

This dashboard is a companion project to [Women in STI Academia](https://github.com/sofialmartins/women-in-sti-academia), the main research repository containing the underlying data, analytical procedures, methodological documentation and research code.

## Author

**Sofia Lopes Martins** — Master's research in Political Science, Department of Political Science (DCP/FFLCH), University of São Paulo (USP), Brazil.
