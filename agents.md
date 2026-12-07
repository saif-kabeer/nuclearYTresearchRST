# Research handoff

Read `progress.md` for the latest verified state and full progress history. Use `Corpus_Continuation/November_17/corpus_status.csv` for source availability and `Contextual_Review_Status.csv` in that folder for transcript review coverage.

Continue in `Corpus_Continuation/November_17/Nuclear_Sustainability_Scientists_300.mqda`. Use MAXQDA's normal import and export workflows, preserve existing assignments and verify each import against its batch ledger. Record the results in `progress.md`.

`Nuclear_Sustainability_Continuation.mqda` is the earlier 300-document project, coded before eligibility review. It is kept unchanged as the audit trail (git tag `pre-scientist-rebuild`). Do not edit it.

## Eligibility (from 6 December 2026)

The final corpus is 300 videos, each with at least one verified scientist who discusses nuclear sustainability in their own words: any dimension, evidence or justification passage, not only an overall verdict. Being present is not enough.

- Scientist: a researcher, or an engineer with a scientific or nuclear degree or role. Regulators and communicators count only with a science or engineering qualification. All fields count (Physical/nuclear, Climate, Biological/ecological, Interdisciplinary, Other field), but each Other-field person is checked against this rule.
- Verification: the field must be stated in the captions or proven by an external profile (institutional page, ORCID, Google Scholar or publication record) whose URL is recorded. A profile counts only with a second link to the video (an affiliation in the captions, the description or an event page). Garbled caption names make same-name matches unsafe.
- Identity of an unnamed speaker may come from the video description or the channel's About page. The field never comes from the channel or the title.
- New videos must be uploaded 2021-01-01 to 2026-10-17 and in English. Videos of 3 minutes or more were screened first. Because that pool held too few eligible videos, clips of 1 to 3 minutes with a verified scientist were also allowed (researcher's decision, 6 December 2026). The scientist and own-words rules are never weakened to reach 300.
- Replacement records are numbered from 321 and prepared with `Corpus_Continuation/prepare_replacements.py`. They are coded to `November_17/Replacement_Import/CODING_BRIEF.md`.

## Working file and the two-part copy on GitHub

The working file `Nuclear_Sustainability_Scientists_300.mqda` must always be complete on disk; it holds everything. GitHub rejects files over 100 MB, so once it reaches 95 MB it is stored in the repository as two halves (`Nuclear_Sustainability_Scientists_300.mqda.part1` and `.part2`) with a checksum file (`.mqda.sha256`), and the full file is git-ignored.

- Before working, from `Corpus_Continuation/November_17`, run `python project_parts.py join`. It rebuilds the full working file from the two parts after a fresh clone or pull and verifies the checksum. If the parts are absent the file is still tracked whole and nothing is needed. It refuses to overwrite a working file that differs from the parts, because that file may hold newer work.
- After working and before committing, run `python project_parts.py split`. Below 95 MB it does nothing; at 95 MB or more it refreshes both parts and the checksum and stages them. Commit and push the parts, never the full file.
- `python project_parts.py check` reports the size and whether the parts match the working file.

## Reading the MAXQDA database

When MAXQDA deletes a coding it does not remove the row from the `Codings` table. It flags the row in `undo_Marker` with TopicID 10, FieldID 0 and Exist 0. Every read-only query that counts or compares codings must exclude those rows: `... FROM Codings WHERE ID NOT IN (SELECT RowID FROM undo_Marker WHERE TopicID=10 AND FieldID=0 AND Exist=0)`. The scripts in `November_17/Contextual_Review` already do this. MAXQDA writes deletions to the file only when the project is closed. Moving documents between groups also writes extra version rows for the same coding ID, so read only the latest row of each ID: `FROM (SELECT *, max(TID) FROM Codings GROUP BY ID) WHERE ID NOT IN (...)`. Reporting scripts get both rules, the keyword-pass exclusion and the effective decision stream from `November_17/Speaker_Discipline_Sources/effective_stream.py`; use it rather than writing new queries.

Codes follow the codebook definitions in HANDOFF.md:
- **Published studies (PUB):** identifiable studies, reports or surveys only, not public opinion in general.
- **Models and scenarios (MOD):** simulations, projections or modelled pathways, not modular reactors.
- **Empirical observations (EMP):** observations, measurements or experiments, not employment.
- **Mythopoesis (MYTH):** a narrative that conveys a lesson, not myth-busting.
- **Professional experience (EXP):** personal experience used as a warrant. Credentials alone are coded as Authorization.

## Corpus extension (records 301-320)

Records 316-320 were re-coded in batch 106 to correct code misuse in batches 92-96 (see progress.md).

The 300-record shortlist includes 20 records with no usable transcript (15 unresolved exports, 5 held language tracks); they stay in the status tables unchanged. Twenty replacements, numbered 301-320, were drawn from the non-shortlisted records of the source sheet's Videos tab (`Corpus_Continuation/source_pool_snapshot.json`). Their selection reasons are in `November_17/Extension_Import/extension_selection.csv`, captions in `Corpus_Continuation/browser_exports_extension` (retrieved with `collect_extension.py`), and the structured-text import file is `November_17/Extension_Import/Extension_Transcripts.rtf` (built by `prepare_extension.py`). They are imported into the working project and coded contextually like the originals; `Contextual_Review/original_text.py` rebuilds their text.

Read full available captions in context. Record cue starts, passage wording, speaker attribution and coding rationale. Verify credentials and speaker identity before drawing disciplinary comparisons. Consult `agent.md` and `HANDOFF.md` for the original research framing and reporting preferences.

## Speaker affiliation codes (05 Speaker affiliation)

Speaker attributions live in `Corpus_Continuation/November_17/Speaker_Affiliations.csv`. Attribute a speaker only from captions or spoken introductions, never from the channel or the video title. Garbled names are marked "(caption wording)". The eight affiliation-type codes are defined in `build_contextual.py` (`speaker_labels`). Apply a code at the unit where the speaker is introduced. Use "Unidentified or affiliation not stated" when nobody is introduced or the affiliation is not given.

## Speaker disciplines

Discipline is recorded per speaker in `Corpus_Continuation/November_17/Speaker_Disciplines.csv`. The groups are Physical/nuclear, Climate, Biological/ecological, Interdisciplinary, Other field and Field not stated. Assign a group only when the field is stated in the captions or introduction, implied by a stated role (confidence "Field implied by role"), taken from a verified profile in `speakers_snapshot.json`, or proven by an external profile as set out under Eligibility. Never use the channel or the title as evidence of field. Change decisions in `Speaker_Discipline_Sources/disc_dec.txt` (index = row of `Speaker_Affiliations.csv`, 0-based) or `disc_split.txt`, then rebuild with `build_disc.py`. Count unique persons with `person_key`, not rows. Document-level variables (`spk_*` counts of unique speakers per group and `scientist_groups_present`) are imported from `Discipline_Document_Variables.xlsx`; MAXQDA imports variables only from .xlsx, .xls or .sav. It writes variable values to `sys_Values` (TopicID 5) only when the project is closed, so switch projects before verifying. Re-importing does not update documents outside a document group; correct those in the Data Editor. Rebuild the analysis and variable files with `python3 Speaker_Discipline_Sources/discipline_analysis.py`.

## MAXQDA analysis exports

Crosstab and Code Relations Browser results are exported to `Corpus_Continuation/November_17/MAXQDA_Analysis_Exports/`. The crosstab counts coded segments and the Code Relations Browser counts pairs of overlapping codings, so a cell can exceed the number of position segments; `Discipline_Analysis.md` counts each segment once per code. In MAXQDA's save sheets, click Save through the accessibility element (app_ax_find "Save" in the Export window) rather than a full-screen click, which cannot be verified. Exports land in `~/Documents/MAXQDA/`; copy them into the export folder.
