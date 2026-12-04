# MAXQDA analysis exports (4 December 2026)

Run in MAXQDA Analytics Pro 27.0.0 on `Nuclear_Sustainability_Continuation.mqda` after contextual coding batch 108. The project then held 300 documents and 16,590 codings, and all 2,100 discipline variable values matched `Discipline_Document_Variables.txt`.

| File | MAXQDA function | Settings |
|---|---|---|
| `MAXQDA_Crosstab_Scientist_Groups.xlsx` | Mixed Methods > Crosstab > Crosstab | Rows: all codes. Columns: every value of the document variable `scientist_groups_present` (Insert all variable values as conditions). Cells count coded segments. |
| `MAXQDA_Code_Relations_All_Codes.xlsx` | Visual Tools > Code Relations Browser | Rows and columns: all codes. Intersection of codes in a segment. All documents. |

## Reading the cells

The crosstab counts coded segments, not documents. A long panel discussion contributes many segments, so read the counts with the document row (`N = Documents`). The Code Relations Browser counts pairs of overlapping codings. One position segment can overlap several codings of the same code, so a cell can exceed the number of position segments. `Discipline_Analysis.md` section 2 gives the same overlap counted once per segment and as percentages.

## Position codes by `scientist_groups_present` (coded segments)

| Group | Documents | Sustainable | Conditional | Unsustainable | Unclear or mixed |
|---|---|---|---|---|---|
| Physical/nuclear | 89 | 86 | 10 | 9 | 3 |
| Climate | 7 | 0 | 2 | 5 | 2 |
| Biological/ecological | 4 | 6 | 0 | 4 | 0 |
| Interdisciplinary | 6 | 1 | 0 | 14 | 0 |
| Physical/nuclear; Climate | 1 | 5 | 0 | 0 | 0 |
| Physical/nuclear; Interdisciplinary | 1 | 0 | 0 | 0 | 0 |
| None | 192 | 59 | 10 | 29 | 5 |
| Total | 300 | 157 | 22 | 61 | 10 |

The group shows which scientists appear in a document, not who made the evaluation. `Position_Speaker_Attribution.csv` and `Discipline_Analysis.md` section 4 attribute each position segment to a speaker.

## Codes overlapping position segments (Code Relations Browser, coding pairs)

| Code | Sustainable | Conditional | Unsustainable | Unclear or mixed |
|---|---|---|---|---|
| Low-carbon electricity | 180 | 14 | 81 | 8 |
| Economic viability | 84 | 15 | 40 | 3 |
| Reliability | 83 | 5 | 5 | 1 |
| Energy security and resilience | 52 | 4 | 18 | 2 |
| Safety and health | 50 | 14 | 18 | 6 |
| Water and resource use | 45 | 3 | 20 | 2 |
| Justice and intergenerational impacts | 34 | 3 | 28 | 1 |
| Radioactive waste | 30 | 11 | 40 | 6 |
| Biodiversity and ecosystems | 27 | 0 | 5 | 1 |
| Authorization | 60 | 11 | 19 | 1 |
| Rationalization | 29 | 3 | 9 | 8 |
| Moral evaluation | 19 | 2 | 13 | 1 |
| Mythopoesis | 22 | 1 | 2 | 0 |
| Published studies and assessments | 33 | 6 | 9 | 1 |
| Statistics and quantitative comparisons | 37 | 4 | 15 | 3 |
| Models and scenarios | 31 | 4 | 5 | 0 |
| Uncertainty and limitations | 10 | 6 | 9 | 2 |
