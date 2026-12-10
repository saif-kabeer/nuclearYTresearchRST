# Contesting sustainable nuclear energy: scientists on YouTube

Research data, coding files, analysis scripts, drafts and figures for a qualitative content analysis of how scientists talk about the sustainability of nuclear energy on YouTube.

The study describes what scientists say. It does not judge whether nuclear energy is sustainable.

## Research questions

- **RQ1.** Which sustainability dimensions do scientists emphasise?
- **RQ2.** What evidence do they use?
- **RQ3.** How do they justify their claims?
- **RQ4.** How does disciplinary affiliation shape whether they present nuclear energy as sustainable, conditionally sustainable or unsustainable?

## Corpus

- Videos collected with the YouTube Data API in October 2026, using 26 English search queries.
- Uploads from 1 January 2021 to 17 October 2026: 2,944 unique videos.
- Final corpus: 300 videos, each with at least one verified scientist discussing nuclear-energy sustainability in their own words.
- 554 different people in the 300 videos; 212 are scientists.
- It is a purposive sample built from search queries, not a random sample of YouTube.

Method and results are written up in `Corpus_Continuation/November_17/Methods_and_Findings_Short.md`.

## Where to start

| You want | Open |
| --- | --- |
| Current state and work log | `progress.md` |
| Short methods and findings | `Corpus_Continuation/November_17/Methods_and_Findings_Short.md` |
| Full methods draft | `Corpus_Continuation/November_17/Methodology_Draft_Q1.md` |
| Findings by research question | `Corpus_Continuation/November_17/Findings_by_Research_Question.md` |
| Active MAXQDA project | `Corpus_Continuation/November_17/Nuclear_Sustainability_Scientists_300.mqda` |
| Codebook | `Nuclear_Sustainability_Codebook_v01.qdc` |
| Journal figures | `Journal_Figures/` |
| Infographic stills | `Figma_Stills/` |

## Folders

| Path | Contents |
| --- | --- |
| `Journal_Figures/` | Journal figures as PNG (`Figure1` to `Figure7`, `FigureS1`). |
| `Journal_Figures/submission/` | The same figures as 3x PNG and PDF, for submission. |
| `Figma_Stills/` | Nine infographic stills for the final 300-video corpus. |
| `Corpus_Continuation/November_17/` | Current working folder: the 300-document MAXQDA project, final manifests, speaker and eligibility tables, contextual review batches, analysis exports and manuscript drafts. |
| `Corpus_Continuation/November_17/Speaker_Discipline_Sources/` | Python scripts that rebuild the speaker, eligibility, corpus and figure tables. |
| `Corpus_Continuation/transcripts/`, `browser_exports/`, `browser_exports_extension/` | Raw caption downloads and browser exports. |
| `Corpus_Continuation/Ready_to_import/`, `Browser_batch/` | Earlier coded import batches and the corpus status tables from November 2026. |
| `Corpus_Continuation/_packages/` | Vendored Python packages used by the transcript scripts. |
| `First_Transcript_Pilot/` | The first coded transcript and its import files. |
| `RST_Review/` | Progress brief prepared for supervisor review, with its ledger and examples. |
| `handoff_export/` | Copies of earlier project notes. |

Root files: `progress.md` (current log), `HANDOFF.md` and `HANDOFF_CURRENT.md` (archived project notes, kept for framing and codebook notes), `requirements.txt`, the codebook, and two practice MAXQDA projects. `Nuclear_Sustainability_Practice.mqda` is a fictional training project, not research data.

## Rebuilding the analysis tables

Run from `Corpus_Continuation/November_17`, in this order:

```
python3 Speaker_Discipline_Sources/build_disc.py Speaker_Discipline_Sources Speaker_Disciplines.csv
python3 Speaker_Discipline_Sources/discipline_analysis.py
python3 Speaker_Discipline_Sources/speaker_level_analysis.py
python3 Speaker_Discipline_Sources/final_eligibility.py
python3 Speaker_Discipline_Sources/final_corpus.py
python3 Speaker_Discipline_Sources/figure_data.py
```

Check the loader with `python3 Speaker_Discipline_Sources/effective_stream.py`.

The `.mqda` files open in MAXQDA.
