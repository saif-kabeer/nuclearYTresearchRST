# MAXQDA analysis exports, final corpus (7 December 2026)

Run in MAXQDA Analytics Pro 27.0.0 on `Nuclear_Sustainability_Scientists_300.mqda` after replacement batch 110. The project held 300 documents, each with at least one verified scientist, and 15,644 codings. All 2,400 discipline variable values (300 documents x 8 variables) matched `Discipline_Document_Variables.txt`.

**Scope: native inventory.** Both exports count every saved coding, including 404 dimension codings from the initial keyword pass that no contextual passage confirmed. The reported results leave those out: `Discipline_Analysis.md` and `Figure_Data_300.json` recalculate the same overlap rule on the 15,240 analytic codings. Position counts are not affected, because the keyword pass assigned no position codes.

The earlier exports in `../MAXQDA_Analysis_Exports/` belong to the first 300-document corpus, before the eligibility check, and are kept for the audit trail.

| File | MAXQDA function | Settings |
|---|---|---|
| `MAXQDA_Crosstab_Scientist_Groups_300.xlsx` | Mixed Methods > Crosstab > Crosstab | Rows: all codes. Columns: every value of the document variable `scientist_groups_present` (Insert all variable values as conditions). Cells count coded segments. |
| `MAXQDA_Code_Relations_All_Codes_300.xlsx` | Visual Tools > Code Relations Browser | Rows and columns: all codes. Intersection of codes in a segment. All documents. |

## Reading the cells

The crosstab counts coded segments, not documents. A long panel discussion contributes many segments, so read the counts with the document row (`N = Documents`). The Code Relations Browser counts pairs of overlapping codings. One position segment can overlap several codings of the same code, so a cell can exceed the number of position segments. `Discipline_Analysis.md` gives the same overlap counted once per segment and as percentages.

"Other field" covers scientists outside the four named groups (for example medicine, engineering, geoscience and the social sciences). Every document has at least one scientist group, so there is no "None" column.

## Position codes by `scientist_groups_present` (coded segments)

| Group | Documents | Sustainable | Conditional | Unsustainable | Unclear or mixed |
|---|---|---|---|---|---|
| Biological/ecological | 6 | 8 | 0 | 4 | 0 |
| Climate | 8 | 4 | 2 | 4 | 2 |
| Climate; Other field | 2 | 0 | 0 | 1 | 0 |
| Interdisciplinary | 7 | 2 | 1 | 14 | 0 |
| Other field | 69 | 23 | 12 | 12 | 2 |
| Physical/nuclear | 192 | 112 | 15 | 19 | 5 |
| Physical/nuclear; Climate | 1 | 5 | 0 | 0 | 0 |
| Physical/nuclear; Interdisciplinary | 1 | 0 | 0 | 0 | 0 |
| Physical/nuclear; Other field | 14 | 11 | 3 | 7 | 1 |
| Total | 300 | 165 | 33 | 61 | 10 |

The group shows which scientists appear in a document, not who made the evaluation. `Position_Speaker_Attribution.csv` and `Speaker_Level_Analysis.md` attribute each position segment to a speaker.

## Codes overlapping position segments (Code Relations Browser, coding pairs)

| Code | Sustainable | Conditional | Unsustainable | Unclear or mixed |
|---|---|---|---|---|
| Low-carbon electricity | 181 | 21 | 67 | 8 |
| Economic viability | 84 | 24 | 39 | 3 |
| Reliability | 87 | 6 | 5 | 1 |
| Energy security and resilience | 52 | 5 | 18 | 2 |
| Safety and health | 49 | 19 | 16 | 6 |
| Water and resource use | 49 | 4 | 22 | 2 |
| Justice and intergenerational impacts | 40 | 3 | 28 | 1 |
| Radioactive waste | 32 | 12 | 38 | 6 |
| Biodiversity and ecosystems | 28 | 0 | 6 | 1 |
| Authorization | 54 | 11 | 18 | 1 |
| Rationalization | 27 | 6 | 10 | 8 |
| Moral evaluation | 18 | 2 | 10 | 1 |
| Mythopoesis | 17 | 4 | 2 | 0 |
| Published studies and assessments | 36 | 8 | 6 | 1 |
| Statistics and quantitative comparisons | 45 | 4 | 19 | 3 |
| Models and scenarios | 31 | 7 | 3 | 0 |
| Uncertainty and limitations | 9 | 7 | 7 | 2 |
