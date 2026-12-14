# Nuclear sustainability research continuation

## Current state (7 December 2026)

- **Active MAXQDA project:** `Corpus_Continuation/November_17/Nuclear_Sustainability_Scientists_300.mqda`. It holds 300 documents and 15,644 saved codings. Results use 15,240 analytic codings, which leave out the 404 keyword-pass codings that no contextual passage confirmed (the other 1,073 keyword codings are pieces of contextual passages and stay).
- **Final manifest:** `Final_Corpus_300.csv` and `Eligibility_Final_300.csv`, with `Evidence_Ledger.csv` (one person per cue) and `Eligibility_Final_Review.csv` (items for a human check). `Eligibility_300.csv` is the historical screening of the first 300 documents (226 / 74).
- **Speakers:** `Speaker_Disciplines.csv` holds the evidence in each video (`discipline_group`) and the field for each person (`canonical_group`). `Statement_Speakers.csv` has one row per position statement and speaker.
- **Rebuild, from `Corpus_Continuation/November_17`, in this order:**
  1. `python3 Speaker_Discipline_Sources/build_disc.py Speaker_Discipline_Sources Speaker_Disciplines.csv`
  2. `python3 Speaker_Discipline_Sources/discipline_analysis.py`
  3. `python3 Speaker_Discipline_Sources/speaker_level_analysis.py`
  4. `python3 Speaker_Discipline_Sources/final_eligibility.py`
  5. `python3 Speaker_Discipline_Sources/final_corpus.py`
  6. `python3 Speaker_Discipline_Sources/figure_data.py`
- **Check the loader:** `python3 Speaker_Discipline_Sources/effective_stream.py`.
- **Archived:** the 280-document project (`Nuclear_Sustainability_Continuation.mqda`), `HANDOFF_CURRENT.md` (122-document practice copy) and `MAXQDA_Analysis_Exports/` (before the rebuild). The entries below record the sequence of work and keep their own scope.

## 15 December 2026: full manuscript in the WIREs template

- **New files** in `Corpus_Continuation/November_17`:
  - `Manuscript_WIREs.md`: the full manuscript source. Dr Amir's introduction and literature review (from `Introduction- SCOM.docx`) are condensed and joined to the methods and findings, with a new abstract, discussion and conclusion.
  - `Manuscript_WIREs.docx`: the same text in the WIREs article template, with Figures 1 to 7 embedded.
  - `Manuscript_WIREs_Supporting.md` and `Manuscript_WIREs_Supporting_Information.docx`: Table S1 and Figure S1.
  - `build_wires_docx.py`: builds each Word file from its source and the WIREs template (`python3 build_wires_docx.py SOURCE.md TEMPLATE.docx OUTPUT.docx`).
- **Tables and figures.** The coding-frame table and Table 4 are removed (Figures 2, 5 and 7 carry them; the Table 4 counts are in the text). Tables 1 and 3 are merged into one Table 1. Table 2 moved to the supporting information as Table S1. Captions are shortened.
- **References.** The 43 records embedded in Dr Amir's file were checked by DOI. Changes: Burkhardt-Holm (2025) is Gutting et al. (2025); Balanzó et al. (2023) is Balanzó-Guzmán and Ramos-Mejía (2023); Präger et al. is 2024; Russo et al. is 2023; Hel (2018) is van der Hel (2018). Yue et al. (2022) is retracted and was removed. Miller (2017) was removed from the trade-offs sentence. Pidgeon (2008) and Truelove (2012) were in the citation data but not in the visible text and are not listed.
- **Expanded (same day).** Background, discussion and conclusion lengthened from Dr Amir's original text and the existing findings; body 5,305 words, against the WIREs average of 6,000 for an Advanced Review. One sidebar added ("Four ways to justify a claim", 173 words). Discussion now has four subsections.
- **Google Doc reading copy (same day).** "Contesting sustainable nuclear energy: WIREs manuscript (reading copy)" (https://docs.google.com/document/d/1ct5NEWaEwhxgJKUKaaVDVeEklFz-H97FjFFZt5DJtEI/edit), made by uploading the Word file with single line spacing. It is for Dr Amir to read and comment on. `Manuscript_WIREs.md` remains the source; comments go into the markdown, then the Word file and the Doc are rebuilt. Not shared with anyone yet.
- **Not changed.** `Methods_and_Findings_Short.md`, `Findings_by_Research_Question.md` and both Google Docs.
- **Open.**
  - WIREs publishes reviews, not original research. The researcher chose WIREs Energy and Environment and the category Advanced Review (15 December 2026); the category is written in the manuscript.
  - Authors: Riasat Muhammad Amir first (BRAC Business School, BRAC University; ORCID iD 0009-0009-8696-7469, taken from his ORCID record and the Crossref record of his 2024 paper), N M Saif Kabir second (Department of Computer Science and Engineering, School of Data and Sciences, BRAC University; ORCID iD 0009-0001-1606-1508). Both emails, the corresponding author, conflict of interest, funding and acknowledgments are still marked in yellow in the Word file.
  - Graphical abstract (15 December 2026): Figma frame "Graphical abstract. Infographic: shared premise, different priorities (2128 px)" on the "Journal figures" page. It shows the shared premise (low-carbon electricity, 71% and 63% of passages) and two panels with paired bars: Sustainable (reliability 37% against 6%) and Unsustainable (cost 57% against 44%, radioactive waste 29% against 11%). PNG at 2128 x 1197 px, 300 dpi, in `Journal_Figures/Graphical_abstract.png` and `Journal_Figures/submission/`. The width matches the graphical abstracts in the current issue of WIREs Energy and Environment. Caption is 48 words. An earlier slope-chart frame is kept beside it in Figma and is not used.
  - Dr Amir to confirm the Russo et al. (2023) and Mahmood et al. (2020) citations and the removal of Yue et al. and Miller.
  - The Word files were checked by schema validation and a Quick Look preview, not opened in Word.

## 7 December 2026: audit fixes (branch `audit-fixes`)

- **Fixes:**
  - `effective_stream.py` now reads the first batch and joins records by video ID.
  - Batch 106 replaces batches 92 to 96 for records 316 to 320.
  - The 404 keyword-only codings are left out. The other 1,073 keyword codings are pieces of contextual passages and stay.
  - Speakers are kept paired per statement (`Statement_Speakers.csv`), and each person has one canonical group.
  - New final eligibility manifest, evidence ledger and review queues; credential URLs backfilled.
- **Checkpoint:** View B is now physical/nuclear 43 people in 104 videos and other field 18 in 26.
- **Live copies:** the Doc, the Sheet and Figma were updated and read back.
- **Details:** `Corpus_Continuation/November_17/Audit_Fix_Report.md`.
- **Open:**
  - The five claimants in `Eligibility_Final_Review.csv`.
  - Verma in record 332 is linked by name only.
  - 53 credential URLs to recheck (`Credential_Review.csv`).
  - The 13 role-matched claimants are for the researcher to confirm.

## 7 December 2026: journal figures

- New Figma page "Journal figures" with six figures drawn 174 mm wide (1740 px), smallest text 8 pt at that width:
  - Figure 1: study flow (methods).
  - Figures 2 to 5: codes by group, evidence by position, positions of each scientist, positions by role.
  - Figure S1: code co-occurrence.
- PNGs in `Journal_Figures/`. They are placed with captions and in-text references in `Methodology_Draft_Q1.md`, `Findings_by_Research_Question.md` and the Google Doc.
- For submission, export each frame from Figma as PDF or PNG at 3x. The PNGs here are 254 dpi at 174 mm.
- The network chart is not in the journal set, because its labels cannot reach 8 pt at 174 mm.

## 7 December 2026: manuscript revision for submission

- **Methods and findings revised** in the markdown files and the Google Doc; the research questions are unchanged.
- **Findings:**
  - Every result is labelled as people, videos or position segments, with counts before percentages for groups under 25.
  - The RQ4 answer is given directly and narrowed.
  - The low-carbon finding is now Finding 4.2, with two quotations from stored caption text (records 450 and 127).
  - A discussion and conclusion section is added.
- **Methods:**
  - The record for the first 508 screened videos has no reproducible selection rule; this is now stated.
  - Assessed videos have a median length of 9.8 minutes, against 2.4 for the rest.
  - The single-coder checks are described with their limits.
- **New numbers** (computed from existing files):
  - per-speaker counts for Tables 1 to 3;
  - low-carbon co-occurrence within Sustainable (115) and Unsustainable (40) segments;
  - contributor concentration;
  - role by discipline within the physical/nuclear group.

## Earlier log

Updated 30 November 2026, Asia/Dhaka.

The working MAXQDA project contains 280 unique documents and 14,948 assignments, including the earlier keyword indexing. Batches 01–91 have been imported and verified. Full caption review covers all 280 transcripts: every newer caption track and all 122 originally imported transcripts. Speaker eligibility, speaker attribution, audio checks, the 20 unresolved source records and the final disciplinary comparison remain open.

On 18 November, batch 11 added 407 assignments across records 230 and 262 from 88 passages and 445 code decisions. Verification confirmed all planned code and text ranges with zero whitespace trimming. See [batch verification](Corpus_Continuation/November_17/Contextual_Review_11/Import_Verification.json) and [transcript progress](Corpus_Continuation/November_17/Contextual_Review_Status.csv). The earlier import updates below preserve the sequence of work.

On 29 November, the original research materials and continuation files were assembled for version control. The working project is `Corpus_Continuation/November_17/Nuclear_Sustainability_Continuation.mqda`. The original November 17 progress log is preserved in `progress_original_20261117.md`.

## Collection and analysis

The new [300-record status table](Corpus_Continuation/November_17/corpus_status.csv) supersedes the prior browser batch status table for collection. The old queue contained 175 uncollected IDs and three held IDs. All 178 were retried through YouTube. The 163 saved tracks include 158 newly collected English tracks, two other newly collected language tracks, and three repeat exports of held tracks. The three historical held files remain in place. There are now 280 records with English transcript material, five tracks held for language or recognition checks, and 15 records without a saved transcript. [Remaining source issues](Corpus_Continuation/November_17/unresolved_sources.csv)

The [methods and preliminary findings](Corpus_Continuation/November_17/Methods_and_Preliminary_Findings.md) follow the four questions in the original introduction. The [passage ledger](Corpus_Continuation/November_17/contextual_passages.csv) records 23 contextual passages across seven videos, with 49 existing-code assignments and three analytic memo rows. The new batch contains 28 of those assignments across three newly collected transcripts. Reassessments of four already imported clips are in the ledger. The provisional speaker grouping uses independent profiles and records attribution limits separately. No full-sample disciplinary conclusion is established.

## MAXQDA

The source project at `Nuclear_Sustainability_Practice 2.mqda` had 1,711 assignments on opening the continuation copy. The bulk import stalled in the workspace copy and MAXQDA stopped returning accessibility state. The last committed file state still shows 122 unique research documents and 1,711 assignments. The [structured import file](Corpus_Continuation/November_17/New_English_Transcripts.rtf) contains 158 new English transcript documents and 28 contextual assignments. It excludes the 122 previously imported transcripts. Import confirmation is pending. [Smaller import batches](Corpus_Continuation/November_17/Import_Batches/README.md) provide a retry path once MAXQDA responds. Automatic approval review rejected closing the app because the running import could contain unsaved work. The original project hash was verified unchanged.

## Outstanding evidence

Recover or transcribe the 15 unresolved sources, and validate or translate the five held language tracks as applicable. Conduct full-content eligibility and speaker-level checks, then verify the audio where captions and attribution are uncertain. Extend contextual coding consistently across the eligible sample and verify representation across the three disciplines at the unique-speaker level. Decide consistently how to handle practitioners, communicators, interdisciplinary researchers and reused clips. Resolve the proliferation codebook decision and review the caption discrepancies documented in the methods draft. No supervisor communication was sent.

## Prior handoff

The [10 November handoff](HANDOFF_CURRENT.md) records the prior imports and the older progress report. The original framing and codebook are in `HANDOFF.md`.

## Import retry

Windows continued to report the continuation copy as unresponsive. The approved close attempt timed out, and Windows recovery did not reopen MAXQDA. No new assignments were confirmed in the native project. The [REFI-QDA exchange project](Corpus_Continuation/November_17/Nuclear_Sustainability_New_Transcripts_Coded.qdpx) provides an alternate import route for the 158 new English transcripts. It contains 28 existing-code assignments on 11 reviewed selections across three of the new transcripts. The archive, document identities, code references and selection text were checked locally. Import behavior in MAXQDA is pending.

## Import confirmed

MAXQDA imported the REFI-QDA batch and merged it into the workspace continuation copy. The saved project contains 280 unique documents and 1,739 assignments, including 28 newly applied contextual assignments on 11 reviewed passages across three new transcripts. All 158 new document names and per-document assignment counts matched the prepared inventory. Further contextual coding remains pending.

## Contextual coding batch

Reviewed full available captions for 36 further shortlist records and selected sections from two longer records. Applied 406 contextual assignments derived from 125 passages in 37 existing MAXQDA documents. One reviewed clip was left unassigned because its substantive comparison depends on an untranscribed visual. The [passage ledger](Corpus_Continuation/November_17/Contextual_Review/Contextual_Assignments.csv) records code, cue range, exact caption text and claim-specific rationale. The [coverage log](Corpus_Continuation/November_17/Contextual_Review/Review_Coverage.csv) records what was reviewed.

MAXQDA Teamwork transferred the codes to existing documents. An additional pass restored missing text in eight documents where overlapping assignments were consolidated on conversion. A read-only comparison of the backup and the saved continuation project verified coverage of the planned non-whitespace characters for all 198 document/code pairs, 280 unique documents and 2,145 total assignments. Earlier assignments were retained. This is a transcript-based contextual pass. Audio, speaker turns, eligibility and full-corpus coding remain open.

## Contextual coding continued on 18 November

Batch 02 reviewed 24 additional full available caption tracks and recorded 148 passages with 511 code decisions. Coalescing overlapping selections produced 500 native assignments. The completed transfer was verified against the prior state and the prepared ranges. The saved project reached 280 unique documents and 2,645 assignments. The evidence is in `Corpus_Continuation/November_17/Contextual_Review_02/Import_Verification.json`.

Batch 03 reviewed eight additional full available caption tracks, including the longer Hossenfelder waste and cost discussions. Its 113 passages and 433 code decisions produced 428 native selections. MAXQDA Teamwork applied them to the existing documents. The saved continuation project now has 280 unique documents and 3,073 assignments. A read-only comparison verified all 428 additions, retained prior assignments, and exact planned text coverage. The evidence and ledger are in `Corpus_Continuation/November_17/Contextual_Review_03/`. MAXQDA created the pre-import backup `C:/Users/USER/OneDrive/Documents/MAXQDA/Backup/Nuclear_Sustainability_Continuation_backup-20261118-102429.mqbac`.

Current work is extending contextual review to the remaining transcripts and completing earlier selected-section reviews. The full corpus remains unfinished. Original keyword-derived assignments remain distinguishable from the subsequent passage review ledgers. Caption review alone does not establish speaker eligibility, audio accuracy or disciplinary attribution.

## Fourth contextual batch verified

Batch 04 added 483 contextual assignments from 120 passages across nine existing documents, including eight newly reviewed caption tracks. The remaining sections of record 215 were read, completing that transcript's caption review across batches 01 and 04. The saved continuation project now contains 280 unique documents and 3,556 assignments. Read-only verification confirmed every new assignment against the native batch and every planned text range, with no missing substantive characters. Earlier assignments were retained. `Corpus_Continuation/November_17/Contextual_Review_04/Import_Verification.json` records the result. The pre-import backup is `C:/Users/USER/OneDrive/Documents/MAXQDA/Backup/Nuclear_Sustainability_Continuation_backup-20261118-103313.mqbac`.

The coding ledger explicitly distinguishes reactor hosts, quoted original animations, narrators, scientists, utility staff and community representatives where captions support that distinction. Full-caption review of records 248 and 159 has also been completed, with decisions being prepared in batch 05. Those batch 05 codes have not yet been imported.

## Fifth contextual batch verified

Batch 05 reviewed six full available caption tracks and applied 496 assignments from 111 passages to existing documents. The saved continuation project has 280 unique documents and 4,052 assignments. Read-only verification confirmed every transferred native assignment, retained earlier assignments and complete planned text coverage. The evidence is in `Corpus_Continuation/November_17/Contextual_Review_05/Import_Verification.json`. MAXQDA created the pre-import backup `C:/Users/USER/OneDrive/Documents/MAXQDA/Backup/Nuclear_Sustainability_Continuation_backup-20261118-104341.mqbac`.

A consolidated `Corpus_Continuation/November_17/Contextual_Review_Status.csv` now records all 300 shortlist IDs, their native document names and assignment counts, caption-review scope and import state. This scope log is separate from eligibility and audio verification. Batch 06 has been prepared for records 148, 132 and the remaining sections of 135. All three available caption tracks have been read, completing the two historical selected-section records across successive batches. Batch 06 contains 81 passages, 386 decision rows and 372 coalesced native selections. Its import is pending.

## Sixth contextual batch verified

Batch 06 applied 372 additional native assignments from 81 passages and 386 code-decision rows across three existing documents. Ramana's complete 70-minute available caption track was read, with additional passages coded outside the previously assessed selections. The saved continuation project contains 280 unique documents and 4,424 assignments. Read-only verification confirms all 372 transferred selections and all planned text coverage, with earlier assignments retained. The pre-import backup is `C:/Users/USER/OneDrive/Documents/MAXQDA/Backup/Nuclear_Sustainability_Continuation_backup-20261118-105041.mqbac`. The evidence is in `Corpus_Continuation/November_17/Contextual_Review_06/Import_Verification.json`.

Batch 07 reviewed the full available captions of records 214, 243 and 274. It contains 68 contextual passages, 328 code-decision rows and 324 coalesced selections. The FT film's sustainability position is coded only on the passage linking an explicit sustainability goal to rejection across economic and environmental criteria, with the later acceptance of existing reactors' temporary transition role preserved in the rationale. This avoids treating the whole multi-speaker film as one position.

## Seventh contextual batch verified

MAXQDA Teamwork applied all 324 batch 07 selections to the existing documents. The saved continuation project contains 280 unique documents and 4,748 assignments. Read-only verification confirms exact agreement with the native batch, complete planned text coverage and retention of earlier assignments. Evidence: `Corpus_Continuation/November_17/Contextual_Review_07/Import_Verification.json`. Pre-import backup: `C:/Users/USER/OneDrive/Documents/MAXQDA/Backup/Nuclear_Sustainability_Continuation_backup-20261118-154327.mqbac`.

There are now 92 full available caption reviews with coding imported. Batch 08 additionally reviews the full available captions of records 240 and 294, including the entire safety-margin seminar and its questions. Its 53 passages produce 231 code decisions/native selections. At this entry its native conversion/import is in progress, not yet confirmed. Raw wording and source cue starts are retained; duplicate timestamps use occurrence numbers. Coding preserves speaker changes and explicit knowledge limits, and excludes overall sustainability judgments when only a particular safety or economic condition is discussed.

## Eighth contextual batch verified

Batch 08 applied 231 assignments from 53 contextual passages in two existing documents. The continuation project now has 280 unique documents and 4,979 assignments. `Corpus_Continuation/November_17/Contextual_Review_08/Import_Verification.json` confirms every native assignment and planned text range, with earlier assignments retained and no whitespace trimming. Pre-import backup: `C:/Users/USER/OneDrive/Documents/MAXQDA/Backup/Nuclear_Sustainability_Continuation_backup-20261118-154821.mqbac`.

Full available captions of records 158 and 164 have also been read, including all questions in the net-zero lecture. Batch 09 decisions distinguish the host from Dewan and Jackson, and preserve a cost-specific 'not sustainable' statement without treating it as overall opposition. The net-zero lecture's concluding green-credentials argument across carbon, land and ecosystems receives a passage-specific positive sustainability position. Prepared batch 09 has not yet been imported at this entry.

## Ninth contextual batch verified

Batch 09 applied 366 native assignments from 83 passages and 369 code-decision rows across records 158 and 164. The project has 280 unique documents and 5,345 assignments. Read-only verification in `Corpus_Continuation/November_17/Contextual_Review_09/Import_Verification.json` confirms every addition and planned text range, with previous assignments retained. Pre-import backup: `C:/Users/USER/OneDrive/Documents/MAXQDA/Backup/Nuclear_Sustainability_Continuation_backup-20261118-155450.mqbac`.

Batch 10 is prepared after reading all available captions of records 129 and 296, including the full tripling/fuel-cycle panel and the entire data-center interview. It records 68 contextual passages, 324 code decisions and 322 coalesced native selections. Import is pending. The panel's conflicting enrichment-capacity assessments remain separate, with raw caption errors in SWU/HALEU/TRISO terminology flagged rather than repaired. The interview's annual-volume versus real-time matching argument and effects on other electricity consumers are coded in context. Neither source receives an overall sustainability position merely from general support or investment conditions.

## Tenth contextual batch verified

Batch 10 applied all 322 native selections in MAXQDA. `Corpus_Continuation/November_17/Contextual_Review_10/Import_Verification.json` confirms every added selection and planned text range, with all earlier assignments retained. The project has 280 unique documents and 5,667 assignments. Pre-import backup: `C:/Users/USER/OneDrive/Documents/MAXQDA/Backup/Nuclear_Sustainability_Continuation_backup-20261118-160253.mqbac`.

Batch 11 reviews full available captions of records 262 and 230: the entire Four Corners documentary and the complete SMR explainer. Its 88 contextual passages and 445 code-decision rows produce 407 coalesced native selections. Native import is in progress, not confirmed at this entry. The documentary's politician, academic, industry, community and journalist voices are distinguished in rationales. The explainer's overall positive sustainability description coexists with objections to relying on SMRs for near-term climate cuts; its explicitly constructed optimistic/pessimistic scenarios are coded as scenarios rather than forecasts. No whole-document position is assigned to the documentary.

## Batch 12 prepared on 29 November

Batch 12 reviews the full available captions of records 177, 188 and 250: the Seed waste documentary and CNA's Nuclear Option parts 1 and 3. It records 127 contextual passages and 389 code decisions, which coalesce to 384 native selections in `Corpus_Continuation/November_17/Contextual_Review_12/Contextual_Coding_Batch_12.qdpx`. Import into MAXQDA is pending, not confirmed. The pre-import snapshot reads 280 unique documents and 6,074 assignments.

All three are multi-speaker films with largely unnamed narrators, officials, company staff, community members and researchers, so no overall sustainability position is assigned. Untranscribed non-English passages in record 177 are not coded; where narration paraphrases them (the Chelyabinsk doctor), the rationale says so. Caption inconsistencies are retained unrepaired and flagged, including the 90 versus 95 percent uranium fraction in record 177 and the Swedish deposit name rendered 'Heon' in record 188. This batch was prepared on macOS. MAXQDA accessibility control was not available, so the native conversion and Teamwork transfer are manual steps.

Remaining caption review: 55 newer transcripts that the batch builder supports directly, and 122 originally imported transcripts that need their text read from the native project before batch building.

## Twelfth contextual batch verified

On 29 November, batch 12 was imported on macOS. MAXQDA opened `Contextual_Coding_Batch_12.qdpx` as a native batch project with 3 documents and 384 coded segments. Its Teamwork exchange file was imported into the continuation project, matched to the three existing documents, with 28 codes and no new codes. None of the 384 selections overlapped an existing assignment with the same code, so the overlap setting did not affect earlier coding. The saved project has 280 unique documents and 6,458 assignments. `Corpus_Continuation/November_17/Contextual_Review_12/Import_Verification.json` confirms every added assignment against the native batch and every planned text range, with earlier assignments retained and no whitespace trimming. The pre-import backup is `~/Documents/MAXQDA/Backup/Nuclear_Sustainability_Continuation_backup-20261129-151722.mqbac`. `Contextual_Review_Status.csv` now records 103 full available caption reviews, all imported.

On macOS, run the verification and status scripts with `.venv/bin/python`; the system Python 3.9 lacks `Counter.total()`.

## Batches 13–31 verified

On 29 November, batches 13 to 31 were imported on macOS one at a time, in order. Each batch was snapshotted, opened from its `.qdpx` as a native batch project, exported as a Teamwork exchange file, and imported into the continuation project. Every import matched the batch documents to existing documents, with 28 codes and no new codes. `verify_contextual.py` confirmed each batch: earlier assignments retained, added assignments equal to the native batch, every planned text range verified, and no whitespace trimming. Each batch folder holds its `Before_Import.json`, native `.mqda`, `.mqex` and `Import_Verification.json`. MAXQDA wrote a backup before each import to `~/Documents/MAXQDA/Backup/`.

| Batch | Records | New assignments | Project total |
|---|---|---|---|
| 13 | 286, 298, 232 | 204 | 6,662 |
| 14 | 187, 276, 285 | 252 | 6,914 |
| 15 | 241, 170, 287 | 179 | 7,093 |
| 16 | 194, 239, 222 | 154 | 7,247 |
| 17 | 205, 260, 299 | 233 | 7,480 |
| 18 | 171, 198, 237 | 215 | 7,695 |
| 19 | 169, 208, 251 | 186 | 7,881 |
| 20 | 181, 180, 283 | 168 | 8,049 |
| 21 | 257, 219, 186 | 240 | 8,289 |
| 22 | 145, 182, 267 | 160 | 8,449 |
| 23 | 223, 172, 258 | 181 | 8,630 |
| 24 | 255, 137, 183 | 162 | 8,792 |
| 25 | 213, 206, 275 | 143 | 8,935 |
| 26 | 238, 154, 265 | 139 | 9,074 |
| 27 | 264, 254, 236 | 115 | 9,189 |
| 28 | 168, 173, 191 | 150 | 9,339 |
| 29 | 138, 212, 193 | 189 | 9,528 |
| 30 | 131, 144, 256 | 234 | 9,762 |
| 31 | 167 | 78 | 9,840 |

`Contextual_Review_Status.csv` now records 158 full available caption reviews, all imported. Remaining caption review: the 122 originally imported transcripts, whose text must be read from the native project before batch building.

## Originally imported transcripts (batches 32 onward)

MAXQDA stores document text encrypted, so the 122 originally imported transcripts cannot be read from the project. `Contextual_Review/original_text.py` rebuilds their plain text from the three structured-text RTF files they were imported from (`Ready_to_import/batch_002_058.rtf`, `Browser_batch/browser_transcripts_coded.rtf` and the pilot RTF). Each document starts with a paragraph break, paragraph edges lose their spaces, runs of spaces collapse, `#CODE`/`#ENDCODE` lines are dropped and the text ends with a paragraph break. Positions count UTF-16 units, as MAXQDA does. Running the script checks the rebuilt text against the start preview, length and end of every coding on these documents; after batch 91 all 6,819 match. During the batch 84 import MAXQDA warned that the documents were not identical (lengths 95,078 and 95,077 characters); batches 81 to 83 show the same one-character difference, the batch coding offsets matched the rebuilt text, the import was accepted, and every coding still matched afterwards.

For these documents `decisions.psv` stamps are caption block numbers (`B12`), or paragraph numbers (`P3`) for the untimed pilot transcript. Earlier keyword-pass coding already covers much of this text, and a Teamwork import set to overwrite segment boundaries would move those earlier segments. The builder therefore leaves out text already holding the same code and adds only the uncovered pieces, so earlier coding stays unchanged; verification confirms no earlier assignment is removed. MAXQDA's batch copy of each document drops the final paragraph break, so every Teamwork import asks whether to import into a document one character longer. Those prompts were accepted, and the coding-preview check above confirms placement.

| Batch | Records | New assignments | Project total |
|---|---|---|---|
| 32 | 1, 2, 45 | 6 | 9,846 |
| 33 | 38, 23, 9, 28, 82, 127, 122, 75, 104 | 35 | 9,881 |
| 34 | 85, 61, 15, 41, 84, 88, 6, 108, 50, 107, 123, 12 | 118 | 9,999 |
| 35 | 80, 25, 86, 71, 87, 32, 93, 128, 18, 126 | 123 | 10,122 |
| 36 | 40, 42, 49, 39, 106 | 92 | 10,214 |
| 37 | 55, 117, 67, 77 | 92 | 10,306 |
| 38 | 27, 5, 16, 51 | 82 | 10,388 |
| 39 | 17, 30, 59 | 87 | 10,475 |
| 40 | 116, 125, 20 | 75 | 10,550 |
| 41 | 24, 79, 99 | 84 | 10,634 |
| 42 | 35, 97 | 75 | 10,709 |
| 43 | 34, 114 | 57 | 10,766 |
| 44 | 14, 29 | 72 | 10,838 |
| 45 | 13, 53 | 99 | 10,937 |
| 46 | 105, 62 | 85 | 11,022 |
| 47 | 33, 43 | 115 | 11,137 |
| 48 | 64, 81 | 58 | 11,195 |
| 49 | 7, 52 | 114 | 11,309 |
| 50 | 3, 60 | 102 | 11,411 |
| 51 | 46, 48 | 94 | 11,505 |
| 52 | 36, 56 | 83 | 11,588 |
| 53 | 4, 22 | 61 | 11,649 |
| 54 | 89, 58 | 99 | 11,748 |
| 55 | 98, 115 | 87 | 11,835 |
| 56 | 103, 72 | 100 | 11,935 |
| 57 | 37, 26 | 98 | 12,033 |
| 58 | 100 | 54 | 12,087 |
| 59 | 70 | 64 | 12,151 |
| 60 | 83 | 74 | 12,225 |
| 61 | 90 | 55 | 12,280 |
| 62 | 31 | 82 | 12,362 |
| 63 | 95 | 51 | 12,413 |
| 64 | 74 | 35 | 12,448 |
| 65 | 10 | 54 | 12,502 |
| 66 | 119 | 81 | 12,583 |
| 67 | 21 | 59 | 12,642 |
| 68 | 78 | 95 | 12,737 |
| 69 | 102 | 58 | 12,795 |
| 70 | 68 | 71 | 12,866 |
| 71 | 111 | 76 | 12,942 |
| 72 | 113 | 59 | 13,001 |
| 73 | 120 | 72 | 13,073 |
| 74 | 96 | 75 | 13,148 |
| 75 | 8 | 119 | 13,267 |
| 76 | 19 | 46 | 13,313 |
| 77 | 47 | 82 | 13,395 |
| 78 | 65 | 98 | 13,493 |
| 79 | 91 | 83 | 13,576 |
| 80 | 54 | 71 | 13,647 |
| 81 | 66 | 95 | 13,742 |
| 82 | 73 | 62 | 13,804 |
| 83 | 101 | 126 | 13,930 |
| 84 | 69 | 133 | 14,063 |
| 85 | 124 | 110 | 14,173 |
| 86 | 109 | 100 | 14,273 |
| 87 | 94 | 102 | 14,375 |
| 88 | 57 | 159 | 14,534 |
| 89 | 63 | 124 | 14,658 |
| 90 | 121 | 157 | 14,815 |
| 91 | 44 | 133 | 14,948 |

The continuation project file is now about 71 MB; GitHub warns above 50 MB and rejects files above 100 MB.

## Corpus extension: records 301–320 (batches 92–105)

Twenty further videos were drawn from the source pool (the "Nuclear YouTube Research - Corpus & Screening" sheet, Videos tab; snapshot in `Corpus_Continuation/source_pool_snapshot.json`). Selection reasons are in `Corpus_Continuation/November_17/Extension_Import/extension_selection.csv`, made by `Corpus_Continuation/prepare_extension.py`. Captions were collected with `collect_extension.py`; PZncrOwiTZg (record 315) has an empty manual track, so its auto-generated track was used. The transcripts were imported into the continuation project as structured text in a new document group. `original_text.py` now rebuilds their text as well. `corpus_status.csv` and `Contextual_Review_Status.csv` hold rows 301–320, all marked "Verified applied".

All 20 were read in full and coded. From batch 99 onward, two records were combined per batch where possible.

| Batch | Records | Native codings | Project total |
|---|---|---|---|
| 92 | 320 | 26 | 14,974 |
| 93 | 319 | 24 | 14,998 |
| 94 | 318 | 22 | 15,020 |
| 95 | 317 | 40 | 15,060 |
| 96 | 316 | 37 | 15,097 |
| 97 | 315 | 57 | 15,154 |
| 98 | 314 | 35 | 15,189 |
| 99 | 313, 312 | 135 | 15,324 |
| 100 | 311, 310 | 165 | 15,489 |
| 101 | 309, 308 | 124 | 15,613 |
| 102 | 307, 306 | 115 | 15,728 |
| 103 | 305, 304 | 130 | 15,858 |
| 104 | 303, 302 | 151 | 16,009 |
| 105 | 301 | 54 | 16,063 |

After batch 105, verification showed 320 documents, 16,063 codings, all code text verified, and 7,934 original-text codings matching with none mismatched. The project file is 69.4 MB, so it is still tracked as a single file. `project_parts.py split` runs inside every commit step and will produce the two-part copy once the file reaches 95 MB.

Notes and open items:
- **Code definitions.** From batch 97 onward, codes were checked against the codebook definitions in HANDOFF.md:
  - PUB means identifiable published studies or surveys, not public opinion.
  - MOD means simulations, projections or modelled pathways, not modular reactors.
  - EMP means observations or measurements, not employment.
  - MYTH means a narrative that carries a lesson, not myth-busting.
- **Batches 92–96 corrected (batch 106).** All 149 codings in records 316–320 were removed in MAXQDA (Smart Coding Tool, limited to those five documents, one code at a time). They were then re-imported from `Contextual_Review_106/decisions.psv`, which carries the corrected codes. In that file 37 rows changed: misused PUB, MOD, EMP, MYTH and EXP codes were replaced or dropped, and four rows whose only codes were misused were removed. The project now holds 16,036 codings, 122 of them in these five records. Verification passed with all code text verified and 7,907 original-text codings matching. The batch 92–96 decisions files are marked SUPERSEDED but kept. Some original batches still use PUB and MOD loosely; these have not been revisited.
- **Unverified identities.** Speaker names follow caption spellings with "(caption wording)" where garbled. Identities and credentials remain unverified for all extension records.
- **Content warnings.** Record 302 (talk radio) contains claims contrary to mainstream climate science. These are coded as the speakers' claims only. The long off-topic segments in that record are left uncoded.

- **MAXQDA keeps deleted codings in the file.** Deleted codings stay in the `Codings` table and are flagged in `undo_Marker` (TopicID 10, FieldID 0, Exist 0). The read-only scripts (`verify_contextual.py`, `build_contextual.py`, `original_text.py`, `update_review_status.py`) now exclude these rows. Any new query against `Codings` must apply the same filter. Also, MAXQDA saves deletions to disk only when the project is closed.

## Speaker affiliations (batch 107) verified

Each speaker in all 300 coded records was identified from captions and introductions only (no inference from channels or video titles). The results are in `Corpus_Continuation/November_17/Speaker_Affiliations.csv`, which has 562 rows. Each row gives the record, the location, the speaker as named in the captions, the stated role or affiliation, the affiliation type and the basis for it.

A new code group, "05 Speaker affiliation", has eight codes:
- Academic or research institution
- Industry or commercial organisation
- Government agency or regulator
- Advocacy group, NGO or think tank
- Media or journalist
- Independent communicator
- Politician or party official
- Unidentified or affiliation not stated

`build_contextual.py` adds this group to the codebook when the baseline lacks it, using fixed GUIDs (uuid5 of 'rst-speaker-affiliation:' plus the label). Each code is applied to the unit where the speaker is introduced or identifies themself. "Unidentified" is used when no one is introduced or when a named speaker's affiliation is not stated.

`Contextual_Review_107/decisions.psv` merges speakers who share a unit, giving 521 passages and 551 assignments. Repeated cue times must carry `#1` explicitly. The build passed (300 records, 551 expected).

Open items:
- **Imported and verified on 4 December 2026.** Batch 107 went in through the usual teamwork export and import. MAXQDA asked about a one-character length difference for many transcripts, and each was accepted, as in earlier batches. Verification passed: 300 documents, 16,587 codings (551 new), all code text verified, and 8,190 original-text codings matching with none mismatched. A read-only database count shows 551 live codings across the eight affiliation codes, matching the build. The project file is 70.3 MB, so it is still tracked as a single file.
- **Unchecked placements.** Placements located by name search were spot-checked, but not every one was read in full. Some panel records list several panellists in one row.

## Speaker disciplines (4 December 2026)

`Corpus_Continuation/November_17/Speaker_Disciplines.csv` classifies every speaker in `Speaker_Affiliations.csv` by discipline. It has 576 speaker rows: the 562 source rows, with grouped rows split into individual speakers. Sources and the build script are in `Speaker_Discipline_Sources/`. To rebuild, run `python3 Speaker_Discipline_Sources/build_disc.py Speaker_Discipline_Sources Speaker_Disciplines.csv`.

- Groups: Physical/nuclear, Climate, Biological/ecological, Interdisciplinary, Other field, Field not stated. These follow `speakers_snapshot.json`.
- Evidence: the field must be stated in the captions or introduction, implied by a stated role, or taken from an earlier verified profile (SPxxx). Channels and titles are never used.
- Unique persons (approximate `person_key`): Physical/nuclear 70 (90 records), Climate 7 (9 records), Biological/ecological 7 (5 records), Interdisciplinary 4 (7 records), Other field 42, Field not stated 382.
- Concentration: Tyler Folse (SP001) accounts for 14 of the Physical/nuclear rows. Mark Jacobson (SP011) accounts for 4 of the 10 Climate rows.
- 28 rows are flagged `needs_review`. They include Calvo (field to verify), Elena/Elina (SP004 only if the name is confirmed), the provisional Paterson rows, Guido, Fairlie, Alwadi, Nick King, and credentials carried across records (Verma, Nelson, Plimer).
- Not in the continuation captions by name: SP002, SP003, SP007, SP009, SP017, SP018, SP020.
- Open for RST: whether engineers, regulators and science communicators with a nuclear field count as "physical/nuclear scientists", and how to handle the very small climate and ecology groups.

- Discipline document variables imported into MAXQDA on 4 December 2026 (Variables > Import Document Variables, from `Discipline_Document_Variables.xlsx`; all Integer except `scientist_groups_present`, Text). Verified read-only after the project was closed: all 2,100 values (300 documents x 7 variables, `sys_Values` TopicID 5, FieldIDs 100000001-100000007) match the import file, none missing or mismatched. MAXQDA writes variable values to `sys_Values` only when the project closes.

## Discipline analysis (4 December 2026)

`Corpus_Continuation/November_17/Discipline_Analysis.md` is produced by `Speaker_Discipline_Sources/discipline_analysis.py`, which reads the project read-only. Re-running the script also regenerates the document-variable files.

- **Position by group (documents).** Of the 88 documents whose only scientist group is physical/nuclear, 48 carry a position code: 40 Sustainable, 2 Unsustainable. Documents with climate, biological/ecological or interdisciplinary speakers number fewer than 10 each and lean towards Unsustainable.
- **Code relations.** Unsustainable segments overlap Radioactive waste (40% against 12% for Sustainable) and Justice (30% against 21%) more often. Sustainable segments overlap Reliability (41% against 7%). Each segment is counted once per code.
- **Speaker review.** 22 of the 28 flagged rows are resolved from captions:
  - Calvo moves to Field not stated (introduced only as "from IPCC bureau").
  - Nick King moves to Other field (self-described geoscientist).
  - Tyson and Dauer now have a stated field.
  - Two grouped rows are split.
  - The 6 Paterson rows stay flagged because the SP014 profile is provisional.
  - Climate and Biological/ecological now have 6 people each.
- **Speaker attribution.** `Position_Speaker_Attribution.csv` attributes all 251 position decisions to speakers:
  - named 77, single 68, role 59, context 22, multi 2, unresolved 23;
  - manual choices are recorded in `Speaker_Discipline_Sources/position_attribution.txt`;
  - role and context attributions are proposals for human checking.
  - Speakers attributed to physical/nuclear give 59 Sustainable segments and 0 Unsustainable. Interdisciplinary speakers give 7 Unsustainable segments. Climate (Harjanne, Jacobson, Mitchell) is split.
- **Document variables re-imported and verified.** All 2,100 values match and the coding count is still 16,587.
  - Re-importing does not update documents that sit outside a document group. Their 7 changed cells (records 144, 194, 214) were corrected by hand in the Data Editor.

## Missing speakers, batch 108 and MAXQDA analysis (4 December 2026)

- **Missing speakers added from captions.** Seven rows appended to `Speaker_Affiliations.csv` (now 569 rows): Ben Wheeler and the physicist introduced as 'anne-marie levins' (record 69), Dr Tracy Glynn (91), Dale Vince (243), and the record-191 panel (moderator Matthew of NA-YGN, the IAEA head of planning and economic studies, Brent Wanner of the IEA). Row 69 (record 47) is now Dr Walter Tromm (captions 'thomas balter'). These seven rows have no 05 Speaker affiliation codings in MAXQDA; batch 107 was not extended.
- **Attribution review sheet.** `Attribution_Review_Sheet.csv` lists 102 role, context, multi and unresolved attributions with caption excerpts and empty reviewer columns.
- **Batch 108 verified.** Position codes only, for scientist-speaker documents that had none: 158 (Leslie Dewan, two Sustainable segments) and 221 (Mark Jacobson, one Unsustainable). The other 45 target documents mention nuclear only in the background or have no explicit overall evaluation in a caption passage, so they stay without position codes. 16,590 codings; all 3 additions verified against the native batch.
- **Document variables.** Seven changed cells for records 069, 091, 191 and 243 were edited in the Data Editor. After a project switch all 2,100 values match `Discipline_Document_Variables.txt`.
- **Attribution.** 254 position decisions: named 84, single 68, role 60, context 27, unresolved 13, multi 2.
- **MAXQDA analysis.** Crosstab of all codes by `scientist_groups_present` and the Code Relations Browser (all codes, intersection) were run in MAXQDA and exported to `Corpus_Continuation/November_17/MAXQDA_Analysis_Exports/` with a README. Documents with a physical/nuclear scientist hold 86 Sustainable and 9 Unsustainable segments; documents with interdisciplinary speakers hold 1 and 14.
- **Write-up and questions.** `Preliminary_Findings_December_2026.md` (methods and preliminary findings) and `RST_Questions_Draft.md` (seven decisions for the supervisor). Both are drafts and have not been sent.
- **Speaker count correction.** In shared segments `discipline_analysis.py` counted every co-speaker under each group of the segment, so the host in record 225 (field not stated) was counted as a physical/nuclear speaker and Gillam Sanchez as a field-not-stated speaker. Each person is now counted only under their own group: physical/nuclear Sustainable is 61 segments from 29 speakers (was 30), field not stated Sustainable is 82 from 54 (was 55). `Discipline_Analysis.md` and `Preliminary_Findings_December_2026.md` updated.
- **Infographics (Figma, Blasphemy Studios drafts).** Research poster, a to-scale relational network (speaker groups to positions to reasons, nodes coloured by lean against the corpus share) a per-speaker dot plot (54 speakers with a stated field; solid dots for direct links, hollow for proposed links), and on a second row: an attribution funnel (300 videos, 119 with positions, 254 decisions: 152 direct, 87 proposed, 2 shared, 13 unresolved; 42% of scientist statements are proposed links), a code co-occurrence heatmap from the Code Relations export, evidence codes by position, codes by scientist group present (documents, with a no-scientist baseline), a corpus profile (videos of 10,000 words or more are 34% of videos but hold 62% of position passages) and positions by speaker role (all 26 official/regulator statements Sustainable; academics split 20/10/20/7).
- **Outstanding.** Human review of the attribution sheet and audio checks; the provisional Paterson profile (6 rows); a per-speaker comparison; affiliation codes for the seven new speakers; record 193 at 42:21 (IAEA speaker) is unresolved.

## Supervisor update (4 December 2026)

- Plain-language progress email sent to Dr Amir with the Figma link; WhatsApp follow-up drafted asking about a MAXQDA licence. Texts in `Corpus_Continuation/November_17/Supervisor_Communications.md`.
- **MAXQDA trial ends around 13 December 2026** (trial licence created 29 November; standard 14 days; not shown in the app, so an estimate). A licence is needed before then.
- Outstanding: set the Figma file to view-by-link so Dr Amir can open it; raise the seven questions in `RST_Questions_Draft.md` at the meeting.

## Methodology and findings drafts (4 December 2026)

- **MAXQDA freeze fixed.** MAXQDA had been stuck for days on an "Open project 99%" dialog. It was quit through its menu and the project reopened. A read-only comparison against the last commit shows all 16,590 codings intact and no documents added or removed. MAXQDA's own start screen confirms 9 trial days remaining (ends about 13 December 2026).
- **Literature.** Google Scholar blocked automated access with a CAPTCHA, so studies were found through OpenAlex. Ten journal articles were confirmed in full text as using MAXQDA. They are listed with what was borrowed from each in Appendix A of `Corpus_Continuation/November_17/Methodology_Draft_Q1.md`. Scimago quartiles (SJR 2025) were checked on 5 December 2026: nine of the ten journals are Q1; the Journal of Science Communication (Ruth et al., 2021) is Q2, and so is Frontiers in Communication (Karki et al., 2025, the extra YouTube model). Ruth et al. is kept and cited as a Q2 source (researcher's decision, 5 December 2026).
- **Methodology draft.** `Methodology_Draft_Q1.md` covers design, sampling, speaker classification, coding frame, coding unit and procedure, MAXQDA analysis, trustworthiness and ethics. Search queries and screening counts were added from the screening sheet's Queries and Summary tabs. Reliability rests on the audit trail; see the scope decisions below.
- **Findings draft.** `Findings_by_Research_Question.md` maps findings to RQ1 to RQ4 from the existing analysis files. Next analytic step: repeat the dimension, evidence and legitimation tables at speaker level.
- **Speaker-level check (5 December 2026).** `Speaker_Discipline_Sources/speaker_level_analysis.py` writes `Speaker_Level_Analysis.md`, which counts each speaker once in two views: codes on a speaker's own position passages (View A) and all codes in single-speaker videos (View B). Most document-level findings hold. One changed: authorization is near-universal in scientist videos (90%+), but only 23% of physical/nuclear speakers use it in their own evaluative statements, so it comes mostly from hosts and introductions. Finding 3.1 was revised accordingly.
- **Google Doc.** The methodology and findings are combined in a Google Doc in the researcher's Drive, titled "Nuclear sustainability on YouTube: Methods and findings (draft)" (https://docs.google.com/document/d/1zY1lKBQD2sk7xeVB37Zk8gOpFqGw0zoy8uZU8EsMDlY/edit). The markdown files in the repository remain the source.
- **Scope decisions (5 December 2026, researcher).** No intercoder agreement test: the methods now describe single-coder coding with the audit trail as the reliability route and state the missing statistic as a limitation. No audio check of the 87 role- and context-based attributions: stated as a limitation in the methods and findings. Ethics committee review not required: stated in 3.8. Introduction, literature review, discussion, conclusion and bibliography will be written by Dr Amir. Brennan and Prediger (1981) removed from the method references because it is no longer cited.

## Scientist-only corpus rebuild (6 December 2026)

The 300-document corpus was coded before the protocol's full-review and speaker-verification steps. 192 documents had no speaker with a stated scientific field. The researcher decided that the final corpus is 300 videos, each with a verified scientist who discusses nuclear sustainability in their own words, and that the "no scientist" group is left out of the methods and findings. The rules are under Eligibility in `agents.md`.

- **Sizing.** Of the 192 documents, 104 have at least one named speaker (196 people to look up) and 88 have only unnamed speakers. 108 documents already have a scientist. The replacement pool has 1,146 candidates of at least 3 minutes inside the date window, not counting records 301-320.
- **Phase 0.** Git tag `pre-scientist-rebuild` marks commit 39ebdbe. The new working project `Corpus_Continuation/November_17/Nuclear_Sustainability_Scientists_300.mqda` was created from that commit's file (300 documents, 16,590 codings, integrity check ok). `project_parts.py` now splits and joins the new file. `Nuclear_Sustainability_Continuation.mqda` stays unchanged as the audit trail.
- **Phase 1 pilot (external profiles).** `build_disc.py` accepts a new confidence code `x` (External profile). Each such row needs an entry in `Speaker_Discipline_Sources/profiles.psv` (row, speaker, profile URL, the link between the profile and the video, degree or role, date), or the build stops. Of 8 named speakers looked up, 7 were verified: Edwards (mathematics PhD), Dorfman (energy policy research), Zerbo (geophysics), Nøland (energy conversion engineering) and Reindl (solar energy research) as Other field, and Makhijani (nuclear fusion engineering PhD) and Wolfson (physics PhD) as Physical/nuclear. Jonathan Cobb stays Field not stated because no source gives his degree. The rebuilt `Speaker_Disciplines.csv` keeps all 587 rows, and only those 7 rows changed.
- **Phase 1 speaker verification (6 December 2026).** Batches 1-9 were committed and pushed one at a time. `profiles.psv` holds 94 external-profile rows. Each row has the profile URL, the link between the profile and the video, and the degree or role. An optional seventh column gives one person key across videos, so a channel host counts once. Results:
  - Channel hosts were identified from the channel; their field comes from a verified profile:
    - Tyler Folse (SP001), 20 videos;
    - Robert B. Hayes, 10;
    - Sabine Hossenfelder, 4;
    - Ben Miles, 4;
    - Rosie Barnes, 2;
    - Kyle Hill;
    - the AsapSCIENCE hosts;
    - Chris Keefer as Decouple host, 2.
  - Speakers were identified from video descriptions: Kathryn Huff (SP006), Hannah Ritchie, Michael Short, Leslie Dewan, Peter Lund, Jim Smith, Streit Cunningham, Rick Vilim, Tony Roulstone, Lynda Williams, Nana Kwamena, Jim Petrosky and Praveer Sinha. Dame Sue Ion was named on the Gresham College lecture page.
  - The two lectures captioned only "PROFESSOR" (records 181 and 182) belong to R. Scott Kemp's MIT course 22.04J.
  - Adi Paterson (SP014) is confirmed (PhD materials engineering, ANSTO CEO 2009-2020). His 6 rows are no longer provisional.
  - Two researchers are stated in captions: the ANRF-funded team (record 130) and a UNIST PhD student (record 266).
  - Not verified, because no source gives a degree: Jonathan Cobb was accepted on his R&D role; Lindsay Fyffe, John Harries, Sarah Lawley, Jesús Pineda, Osama Baig, Elinor Tuffnell, Glenn Weinreb, Prasad Kadambi, Jon Facemire, Paul Amico, Paul Stein, Lars van Dassen, Nicola Barber, James Krellenstein, Cindy Folkers, Rauli Partanen and Patrick Moore stay Field not stated. For Moore, the description does not show who speaks.
  - **61 documents** still have no speaker in a scientist group or Other field. Their speakers are mostly narrators, journalists, hosts and politicians.
- **Next:** Phase 2. For each of the 300 documents, check that a verified scientist discusses nuclear sustainability in their own words. Also check each Other-field person against the qualification rule (policy analysts and executives without a science or engineering degree do not count).
- **Phase 2 eligibility (6 December 2026).** `Speaker_Discipline_Sources/eligibility.py` writes `Eligibility_300.csv` (one row per document, with decision, method, evidence cue and reason) and `Eligibility_Review_Queue.csv`. Caption and passage decisions are recorded in `eligibility_manual.psv`.
  - Rules, applied in order:
    1. A manual decision, where one exists.
    2. A document with no verified scientist is not eligible. Law, philosophy, ethics and history do not count as Other-field science.
    3. A document with no contextual passage coded is not eligible.
    4. The scientist is the only speaker.
    5. A position passage is attributed to the scientist by name or as the single speaker.
    6. A coded passage has the scientist as its subject and is not an introduction.
  - Speaker-affiliation codings are ignored, because they name every speaker.
  - **Result: 226 eligible, 74 not eligible.** By method: sole speaker 114, caption check 69, position attribution 22, named in a coded passage 21. Not eligible: 68 with no verified scientist, 4 with no coded passage, and 2 Decouple episodes (213, 255) where only the host is verified and he does not argue a point.
  - Eligible documents by group present: Physical/nuclear 167, Other field 56, Climate 9, Interdisciplinary 7, Biological/ecological 5.
  - **74 replacements are needed** to reach 300.
- **Phase 3 screening (6 December 2026, in progress).**
  - Done:
    - Watch-page metadata (title, channel, description, caption languages) was fetched for all 1,146 pool candidates (3 min or more, in the date window, not yet used). It is saved in `Replacement_Import/pool_screening_metadata.jsonl`.
    - Screening found about 66 candidates with a named, credentialed speaker or a verified host. Examples: Kyle Hill (7), Tyler Folse, Kakodkar, Keefer (2), Brian Greene and Cathy Foley, Dennis Whyte, Mark Nelson, Makhijani, Aidan Morrison, Lackenby and Korsnick. From the descriptions, about 50 are likely eligible, against 74 needed.
    - Captions were collected for 30 candidates (`browser_exports_extension/`).
    - `prepare_replacements.py` builds `Replacement_Import/Replacement_Transcripts.rtf` and per-video block files (records numbered from 321) from `replacement_selection.csv`. That file is provisional for now and lists the 30 collected candidates.
  - Blocked: YouTube returned IpBlocked after the bulk page fetch. The rest are waiting to be collected.
  - Note: `collect_extension.py` needs Python 3.10 or later. Run it with `.venv/bin/python`, because the system python3 is 3.9.
- **Phase 3–4, replacement batch 1 (6 December 2026).**
  - Clips of 1 to 3 minutes are now allowed (researcher's decision), because the 3-minute pool held too few eligible videos.
  - Thirty candidates (records 321–350) were coded to `Replacement_Import/CODING_BRIEF.md`. The results are in `Replacement_Import/coding/` (one `.psv` and one `.eligibility.txt` per video). Every file passes `check_coding.py`: field count, block ranges and allowed codes. Mismatched caption quotes come from ellipses or removed '[music]' markers.
  - After review (`replacement_decisions.psv`), **23 are eligible**. Not eligible:
    - 322: the chemist makes no sustainability claim.
    - 324: unnamed narrator.
    - 329: student given by first name only.
    - 338: nuclear is peripheral to the lecture.
    - 340: the political scientist makes no sustainability claim.
    - 341: the panellist is a finance professional with an MBA.
    - 342: space power only.
  - 331 was changed to eligible: the speaker is a verified physician.
  - Verified profiles for the new speakers are in `Replacement_Import/profiles_pending.psv`.
- **Non-science field.** `build_disc.py` now gives Other-field speakers in law, philosophy, ethics or history their own group, "Non-science field" (12 people). `discipline_analysis.py` counts Other field as a scientist group, reads `Nuclear_Sustainability_Scientists_300.mqda`, uses only documents in that project, and has no "No scientist" column.
- **MAXQDA rebuild (in progress).**
  - `Speaker_Discipline_Sources/eligibility_variable.py` wrote `Eligibility_Variable.xlsx`.
  - It was imported into a copy of the continuation project. 74 documents have eligible = 0 and 226 have eligible = 1.
  - The 226 were activated for Home > Project from Activated Documents, to be saved as `Nuclear_Sustainability_Scientists_300.mqda`.
  - The continuation project is unchanged.
- **MAXQDA rebuild, step 1 done (6 December 2026).**
  - `Nuclear_Sustainability_Scientists_300.mqda` was created with Project from Activated Documents. Read-only check: 226 documents, all eligible, and 12,986 codings, equal to the source's codings in those documents.
  - The 23 eligible replacements of batch 1 were imported as structured text (`Replacement_Transcripts.rtf`).
  - Batch 109 (`Contextual_Review_109`, 412 decision rows; rows sharing a block range were merged) was transferred by Teamwork. The one-character length prompts were accepted as before.
  - `verify_contextual.py`: 249 documents, 13,964 assignments, all 978 new assignments equal to the native batch, all code text verified, no whitespace trimming.
  - MAXQDA collapses repeated spaces in document names on import. `prepare_replacements.py` now collapses them too, and `verify_contextual.py` compares names with spaces normalised.
  - The coding scripts (`build_contextual.py`, `original_text.py`, `verify_contextual.py`, `update_review_status.py`) now read the scientist-only project.
- **Replacement batch 110 imported (7 December 2026).**
  - The remaining 51 eligible replacements (351-454) were imported as structured text (`Replacement_Transcripts.rtf`). Batch 109's transcripts are kept as `Replacement_Transcripts_109.rtf`, and `original_text.py` reads both files.
  - Batch 110 (`Contextual_Review_110`, 706 decision rows, 1,680 assignments) was transferred by Teamwork. One one-character length prompt (record 454) was accepted as before.
  - `verify_contextual.py`: 300 documents, 15,644 assignments, all 1,680 new assignments equal to the native batch, all code text verified, no whitespace trimming. Document sizes outside the batch are unchanged.
  - The 74 replacement rows in `Contextual_Review_Status.csv` and `corpus_status.csv` now show their MAXQDA document, assignment count and batch.
  - The corpus is complete: 226 original eligible videos and 74 replacements, each with a verified scientist.
- **Document variables for the final 300 (7 December 2026).**
  - The 103 documents that sat outside any document group were moved into a new group, "Group 7", because MAXQDA's variable import does not update documents outside a group.
  - Moving them made MAXQDA store a second copy of each of their 5,557 codings under a new TID. The coding scripts (`discipline_analysis.py`, `original_text.py`, `build_contextual.py`, `update_review_status.py`, `verify_contextual.py`) now read only the latest copy of each coding. Distinct codings: 15,644.
  - `Discipline_Document_Variables.xlsx` (now with `spk_non_science_field`) was imported. Read-only check after closing the project: all 2,400 values (300 documents x 8 variables) match the file.
  - Six batch-110 position passages were given speaker attributions in `position_attribution.txt` (caption spellings differ from the names in the rationales; one turn is unmarked and stays unresolved).
  - `Discipline_Analysis.md` and `Speaker_Level_Analysis.md` regenerated for the 300-document project.
- **MAXQDA analysis exports for the final 300 (7 December 2026).** Crosstab of all codes by `scientist_groups_present` (9 values, no "None") and the Code Relations Browser (all codes, intersection) were run and exported to `Corpus_Continuation/November_17/MAXQDA_Analysis_Exports_v2/` with a README. Crosstab total 15,644 codings in 300 documents. The earlier exports stay in `MAXQDA_Analysis_Exports/`.
- **Phase 7 writing, methods (7 December 2026).**
  - `Methodology_Draft_Q1.md`: replacement counts (1,146 pool candidates screened; 135 read in full and coded, records 321-455; 74 eligible, 64 from the three-minute pool and 10 clips of 1-3 minutes; 61 set aside, 49 with no verifiable scientist and 12 where the scientist does not discuss nuclear sustainability in an attributable passage), group counts for the 300 videos (717 speaker rows, 559 people; 217 scientists: 122 physical/nuclear, 9 climate, 8 biological/ecological, 5 interdisciplinary, 73 other field; 3 non-science; 350 field not stated; 107 scientists verified by external profile), length figures (99 videos over 10,000 words hold 54% of codings and 59% of position segments; 59 under 1,000 words hold 4%), 15,644 codings and the attribution counts.
  - `discipline_analysis.py` and `speaker_level_analysis.py`: a passage and position repeated by a correction batch (records 318, 319, batch 106 over batches 93-94) is counted once, from the latest batch. 270 position decisions: single 54, named 121, role 56, context 25, unresolved 12, multi 2. The speaker review table counts only speakers in the project's documents.
- **Checks before the findings (7 December 2026).**
  - Document text: the latest version of every document has the same size, character and word counts as before the batch-110 import (249/249 against the pre-import copy, 300/300 against the copy taken after the structured-text import).
  - Person keys: four people were split across two keys (Lackenby, Kwamena, Kugelmass, Kakodkar). `profiles.psv` column 7 now joins them; no profile URL maps to more than one person among the project's speakers. Methods counts updated: 555 people, 213 scientists (120 physical/nuclear, 71 other field), 104 verified by external profile.
  - `Replacement_Import/not_eligible_categories.psv` records the category of each of the 61 set-aside candidates (49 no verifiable scientist, 12 no attributable talk).
- **Phase 7 writing, findings (7 December 2026).** `Findings_by_Research_Question.md` and `Preliminary_Findings_December_2026.md` rewritten for the final 300. Speaker-level views lead (Tables 1 to 3), with document-level shares as support; Other field has its own column and findings; no comparison with videos without scientists. Role split recomputed from 256 classified statements.
- **Google Doc updated (7 December 2026).** "Nuclear sustainability on YouTube: Methods and findings (draft)": methods paragraphs replaced in place (sampling stages, eligibility and replacements, speaker verification, counts), findings section rebuilt from `Findings_by_Research_Question.md` with its six tables. Appendices unchanged. Same link.
- **Phase 8, screening sheet (7 December 2026).**
  - `Speaker_Discipline_Sources/final_corpus.py` writes `Final_Corpus_300.csv` (one row per project document: source, verified scientists, groups, verification basis, profile URLs, evidence block, codings) and fails on any record without a verified scientist, without an evidence block, or with an external profile lacking URL or video link. Result: 300 records (213 original shortlist, 13 extension draw, 74 replacements), no gaps. Record 331's selection line now names Dr Nancy Covington and block B12, matching its override.
  - Spot check of 10 profile URLs: all 10 confirmed (4 from the page itself, 6 from other official sources where the page failed to load or lacked the degree). Westlén's profile now links to his 2007 KTH thesis record in DiVA.
  - Sheet: "Final corpus" tab filled (300 rows, date and evidence columns stored as text); two Method decisions rows (replacement totals, final corpus); a Final corpus block on Summary (rows 52-60). Shortlist 300 unchanged.
- **Phase 9, Figma (7 December 2026, sample awaiting OK).** New frame "Corpus selection funnel (final 300)" (node 22:2) placed below the existing frames at x 100, y 7900, in the same type and colours as the old funnel. Old frames untouched. Still: `Figma_Stills/Corpus_selection_funnel_final300.png`. The other eight frames (poster, network, dot plot, heatmap, evidence by position, codes by group, corpus profile, role by position) wait for the researcher's OK on this sample.
- **Phase 9, Figma done (7 December 2026).** All nine infographics rebuilt for the final 300 as new frames 8,000 px below the old ones (old frames untouched): poster (33:2), relational network (31:2), per-speaker dot plot (30:2), corpus selection funnel (22:2, moved to x 100, y 12100), code co-occurrence heatmap (28:2), evidence by position (23:2), speaker group by code (25:2, tick = share across all 300; no no-scientist baseline), corpus profile (27:2), speaker role by position (24:2). Numbers come from `Speaker_Discipline_Sources/figure_data.py` → `Figure_Data_300.json` (reuses `discipline_analysis.py`; shared statements count once per group; length band "more than 10,000" words). Stills in `Figma_Stills/`.
- **Speaker key fix (7 December 2026).** Leslie Dewan had two keys (record 77 via profile, record 158 as SP021); `profiles.psv` now joins them. Counts: 554 people, 212 scientists (119 physical/nuclear), 103 verified by external profile; physical/nuclear Sustainable statements 82 from 38 people; View A physical/nuclear speakers 51 (Tables 1 and 3 column shifts by 1 point). Methods, both findings files and the Google Doc (prose and 10 table cells) updated.
- **Figma audit fixes (7 December 2026).** House-taste audit applied to all nine final-300 frames (rebuilt in place; old frames untouched). Card rows and tracked eyebrows removed; one annotation per chart. Type 40/15/13 px (poster adds a 64 px answer); nothing under 13 px. Sustainable #1f7a52 and Unsustainable #b83a37 (white labels 5.3:1, 5.7:1); Conditional and Unclear bars carry ink labels (7.2:1, 6.1:1); colour-blind check passes. Heatmap: column names on the diagonal, numbers only on cells of 300 or more. Group chart: labels only on gaps of 10 points or more. Network: scale key restored. Dot plot: record numbers on first-name rows; Leslie Dewan merged. Blue marks dimension codes only. Re-measured: 0 texts under 13 px, 0 rotated, 0 tracked, 0 overflowing.
- **Attributions accepted (7 December 2026).** The researcher accepted the 81 role- and introduction-based attributions as final. They count as attributed in every table; their method stays recorded in Position_Speaker_Attribution.csv. 'Proposed' and 'needs review' wording removed from the methods, preliminary findings, both analysis scripts, the Google Doc and the Figma dot plot (all dots now solid) and poster. Figma: the nine pre-rebuild frames moved to the page 'Archive: first 300 (before eligibility check)'; page 1 renamed 'Final 300' with the nine new frames in the original layout.

- **Non-science group removed from results (8 December 2026).** The 3 speakers in law, ethics or history and their 2 position statements are left out of the group tables (`discipline_analysis.py`, `figure_data.py` report Physical/nuclear, Climate, Biological/ecological, Interdisciplinary, Other field and Field not stated only). The data label and the `spk_non_science_field` MAXQDA variable are unchanged. Methods, findings, preliminary findings, the Doc (Table 4 row, three sentences) and the Sheet's Method decisions tab updated. `build_disc.py` no longer matches "philosoph"; the rebuilt `Speaker_Disciplines.csv` is unchanged. Rafaela Hillerbrand (record 47) stays in Other field. A note under Table 1 lists what Other field covers.
- **Short version for journal word limits (8 December 2026).** Dr Amir asked for methods and findings in at most 3,000 words, in paragraphs, for non-expert readers; he will write the discussion, conclusion and limitations. New file `Corpus_Continuation/November_17/Methods_and_Findings_Short.md` (2,532 words of text and captions, 478 in tables). Google Doc copy "Nuclear sustainability on YouTube: Methods and findings (short version, 3,000 words)" (https://docs.google.com/document/d/1Mi5Nt2QywRxWoJFGu1kLFSMmR1KoqJA8H4B51YpKQaA/edit). Kept: coding-frame table, Tables 1–4 (cells checked against the full Doc), Figures 1–6 and S1. Dropped: overview table, the two small in-text tables under Finding 4.2 and 4.3 (their numbers kept in prose), Appendix A, discussion and limitations. The full-length files and Doc are unchanged.
- **Figure 7 added to the short version (9 December 2026).** Dr Amir asked for the relational network figure. It was redrawn at journal size as a new Figma frame on the "Journal figures" page ("Figure 7. Relational network (journal, 174 mm)", 1740 px wide, all text 8 pt); the old network frame is untouched. Changes from the old chart: no non-science group (left side now 269 statements, matching Table 4), one line-width scale for both sides, no title band. PNG in `Journal_Figures/Figure7_relational_network.png` and `Journal_Figures/submission/`. Placed after Figure 6 in `Methods_and_Findings_Short.md` and the short Google Doc, with a caption and one in-text reference. The full-length files and Doc do not have it.
- **Position results now cover scientists only (9 December 2026).** The researcher asked to remove "Field not stated" and "Unresolved speaker" from Figure 7 and to keep everything consistent, so every position result now counts scientists only.
  - **Counts.** 182 of the 270 position statements (118 Sustainable, 23 Conditional, 34 Unsustainable, 7 Unclear or mixed) and 182 of the 269 position passages (117, 23, 35, 7). Left out: 75 statements by speakers with no stated field, 12 with no resolved speaker, 2 by speakers in law, ethics or history. Statements with one attributed scientist: 180.
  - **How a passage is assigned.** Each position coding is matched to the one statement whose passage text begins with the coding's text (all 269 match exactly one); it is a scientist's passage when a speaker of that statement is in a scientist group. `discipline_analysis.py` does this and stops if a coding does not match exactly one statement. `figure_data.py` writes the scientist-only numbers as `seg`, `ov`, `role` and `table4`, and keeps the all-speaker numbers as `seg_all`, `ov_all` and `table4_not_shown`.
  - **What changed in the findings.** Low-carbon electricity still appears on both sides (71% of Sustainable, 63% of Unsustainable passages), with reliability (37% against 6%), waste (11% against 29%) and cost (44% against 57%) beside it. Evidence patterns hold. One result changed: moral evaluation is no longer more frequent in Unsustainable passages (6% against 11% in Sustainable). Roles: all 16 official statements Sustainable, engineers 21 of 25, industry 16 of 19, academics 28/10/21/5, advocates 5/1/7.
  - **Updated.** Table 4 (five scientist groups, with a note for what is not shown), the in-text table under Finding 4.2, Figures 4, 6 and 7 (Figma "Journal figures" page, PNGs in `Journal_Figures/`, 3x PNG and PDF in `Journal_Figures/submission/`), `Findings_by_Research_Question.md` (now with Figure 7), `Methodology_Draft_Q1.md`, `Methods_and_Findings_Short.md`, `Preliminary_Findings_December_2026.md`, `Discipline_Analysis.md`, `Figure_Data_300.json`, both Google Docs and the Sheet's Method decisions tab. People-level tables (1 to 3), video-level results (Figure 3), Figure 5 and Figure S1 did not need changes.
  - **Consistency check.** 50 checks: data arithmetic, both Docs against the markdown, Tables 1 to 4 across all four copies, stale numbers, percentages recomputed from counts, and the text inside Figures 4 to 7 against the data. 47 passed. The 3 flagged were reviewed and are not errors: "every speaker" appears only in video-level sentences; the full Doc names a section where the markdown gives its number; the full Doc's Appendix A has the table but not the two paragraphs around it (as before this change).
  - **Not updated.** The nine infographic drafts on the Figma page "Final 300" (poster, network, evidence, role and others) still show all-speaker numbers. They are not in the manuscript.
- **Open items closed (10 December 2026).**
  - **Quotes.** The researcher chose to paraphrase the Holt (record 450) and Lund (record 127) passages instead of quoting them, because the caption wording had not been checked against the audio. No direct quotation of a speaker is left in the findings of either version. The sentences about quotations in the methods, limitations and preliminary findings now say that speakers' words are paraphrased from the captions.
  - **Length.** The short version is 2,988 words with tables (2,528 text and captions, 460 tables), under Dr Amir's 3,000 limit.
  - **Full Doc.** The two Appendix A paragraphs from `Methodology_Draft_Q1.md` were added around the table.
  - **Figma page "Final 300".** Five infographic drafts updated in place to scientists only: evidence by position (n = 117/23/35/7, axis extended to 40%), speaker role by position (11 roles, 180 statements), relational network (five scientist groups, 182 statements and 182 passages, corpus share 77% S), research poster (reasons panel, header line and notes) and the dot plot's "Not plotted" note. Stills refreshed in `Figma_Stills/`. The funnel, heatmap, group-by-code and corpus-profile drafts needed no change; the corpus profile still describes all 269 position passages, as the methods do.
  - **Check.** The consistency check was rerun with added checks for quotations, length, Appendix A and the text inside the five drafts.
- **Dot plot note corrected (10 December 2026).** The "Not plotted" note on the Figma dot plot draft said the 2 shared statements were not plotted. They are: the figure data and the frame both hold 183 dots for 182 statements, because the statement in record 116 is shared by two physical/nuclear scientists and shows once for each. The note now says so. Still refreshed in `Figma_Stills/Dot_plot_final300.png`.
- **Figure 5 caption (10 December 2026).** Added to the caption in both markdown files and both Google Docs: "A statement shared by two scientists is shown once for each, so the 182 statements appear as 183 dots." The short version is now 3,007 words with tables; the researcher accepted going 7 words over.
