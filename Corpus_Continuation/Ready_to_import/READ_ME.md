# Corpus continuation record

Updated 9 November 2026, Bangladesh time.

## Completed

- Read the supplied Google Sheet, **Nuclear YouTube Research - Corpus & Screening**, and retained a local snapshot of its 300-record shortlist and speaker metadata.
- Retrieved 56 additional English caption tracks: 47 automatic tracks and 9 publisher-supplied tracks. The tracks contain approximately 302,343 words and cover approximately 32.88 hours by their final caption endpoints. This is caption coverage, not an independently measured video duration.
- Preserved each downloaded track in `../transcripts/` as JSON with cue start/duration values and as plain text. No audio transcription or correction was performed.
- Imported the 56 documents and **685 code assignments** into `Nuclear_Sustainability_Practice 2.mqda` at the repo root using the already established MAXQDA structured-text format.
- The MAXQDA project visibly showed **692 total code assignments** after import: 685 in this batch plus the original video's 7. The original video and codebook were not reimported. The project now contains 57 transcript documents.
- No changes were made to the source Google Sheet.

## What the coding contains

The batch combines two explicitly recorded methods:

- **57 assignments from assessed passages.** Boundaries, rationales and existing codebook GUIDs are in `coding_ledger.csv`; the selected cue ranges are in `assessed_ranges.json`.
- **628 assignments from explicit topic expressions.** These identify topic-bearing passages in the longer material using the nine sustainability-dimension codes. They are an initial retrieval/coding pass, not a completed contextual interpretation. The exact expressions are in `topic_rules.json`, and each match is recorded in the ledger.

The two methods should not be pooled as completed interpretive coding. Topic matches can include questions, reported positions, embedded clips and statements that a speaker subsequently disputes. No overall sustainability position was inferred from keywords, a title, a professional affiliation, or general support for nuclear power. No reliability/agreement statistic was calculated.

The nine documents with assessed ranges are `Ud_E5YD5D38`, `Ptrdh1waEzU`, `HqelV0ewakE`, `Mby5oFWK3w8`, `j7f-K73aMW8`, `pDfhcR8YWS0`, `vib-WK_rib0`, `MZ7fIyJ0fOw` and `qlbAof7-RLo`. The Sinha interview `vib-WK_rib0` received no code from those assessed ranges: its policy-process discussion was not forced into a sustainability category. These selections do not constitute a disciplinary or representative pilot sample.

All retrieved captions were retained, including uncoded material. Only whitespace was normalized for import. Original cue text remains in JSON. Timestamp labels and source metadata are outside coded text. Where an assessed range overlaps another, boundaries are split so the appropriate codes can coexist; code-assignment counts therefore are not counts of unique claims.

## Remaining collection: 243 records

- **1 track-language issue:** shortlist 11, `DSNtNqfCxeM`, exposed a Romanian track and no English track. It was not translated or excluded from the sample.
- **3 blocked downloads:** shortlist 59 `NDkXOp4jV3c`, 60 `8amURVt_KUg`, and 61 `ME14hbgrX0Q` returned `IpBlocked`.
- **239 not attempted:** shortlist 62 through 300. Collection stopped after three consecutive service blocks. A later attempt could list a track but fetching its text was still blocked; the resumed collector stopped after three further blocked fetches.

`remaining_queue.csv` lists every outstanding record and its exact status. Missing text was not reconstructed from titles or descriptions. A publisher-transcript fallback for shortlist 158 was not retrieved in this session.

## Pending analysis and verification

- Contextual coding of the longer transcripts, including evidence, legitimation and overall position where warranted.
- Passage-level speaker attribution, especially reaction clips, interviews, panels and news reports. The contributor field copied from the source sheet is metadata, not speaker identification for each passage.
- Audio/caption alignment, caption completeness, and correction of transcription errors. In `Ptrdh1waEzU`, the available final cue ends at “loss of off-site”; it was preserved without inventing an ending.
- Final eligibility, publication metadata and disciplinary classification. Credential statuses in the sheet were retained as source claims and were not freshly verified.
- Final selection of the 300-video sample and any cross-discipline comparisons. The source remains a preliminary shortlist.

## Files and resumption

- `batch_002_058.rtf`: the file **already imported**. Do not import it again into this project.
- `coding_ledger.csv`: one row per assignment, exact imported text, method, rationale, timing and existing code GUID.
- `transcript_blocks.csv`: all 3,614 imported text blocks, including uncoded blocks, with cue-index boundaries.
- `corpus_status.csv`: all 300 shortlist records, source metadata, work stage, import status and raw-file checksums where available.
- `remaining_queue.csv`: the 243 records still without imported transcripts.
- `batch_summary.json`: counts and observed import outcome.
- `../source_snapshot.json` and `../speakers_snapshot.json`: source-sheet snapshots.
- `../retrieval_log.jsonl`: chronological download attempts; earlier failures are retained even where a later attempt succeeded.

Resume collection from the remaining queue when public caption access is available. The collector skips existing caption files and the first user-supplied transcript; it also skips the known non-English-only track. Any subsequent import must exclude all 57 documents already imported. Do not rerun the original batch preparation over the completed status files without making a separate next-batch output directory.

Source sheet: https://docs.google.com/spreadsheets/d/1pJCPJNiOOnbMhuOfUzEfhi1A2hPI6bbQ13BkipQ39p8/edit
