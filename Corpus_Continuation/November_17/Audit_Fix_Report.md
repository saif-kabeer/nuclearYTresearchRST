# Audit fixes: before and after (7 December 2026)

Branch `audit-fixes` from commit `aed0fd7`. The native MAXQDA project, `RST_Review/` and every `Contextual_Review*/` ledger are unchanged: their SHA-256 hashes were checked against a snapshot taken before the work started.

## What reproduced

| Audit finding | Reproduced on aed0fd7 | Fix |
|---|---|---|
| Keyword pass counted in results | Partly. Native IDs 1–1711 match the ledger row for row (1,612 active: 1,477 keyword, 135 assessed, 0 mismatches). But the contextual importer left out text that already held the same code, so 1,073 keyword codings are the pieces of contextual passages that cover them (no keyword coding overlaps a separate coding of its code). Dropping all 1,477, as the audit proposed, removed contextual coding: four contextual decisions (CARB in records 6, 19, 21, 68) then had no coding left | `effective_stream.analytic()` leaves out only the 404 keyword codings that no contextual passage of the same code contains; 15,644 kept as saved inventory |
| Unnumbered first batch skipped | Yes. 72 decisions in project records | The loader reads it first |
| Pilot record 1 dropped by name split | Yes, in View B | Records join by video ID |
| Batches 92–96 mixed with 106 in View B | Yes | Batch 106 replaces 92–96 for records 316–320 |
| Speaker pairs sorted apart | Roles swapped in record 117; record 116 lost one group entry. Disciplines in 117 were in the right order by chance | Groups and roles joined in speaker order; `Statement_Speakers.csv` has one row per statement and speaker; record 116 and 117 checks in the script |
| 11 person keys in two groups | Yes (groups summed to 565 against 554 people) | `canonical_group` per person; evidence for each video kept; `identity_review.csv` |
| Eligibility script overwrites history | Yes | Re-screens now go to `Eligibility_Rescreen.csv`; `final_eligibility.py` builds `Eligibility_Final_300.csv` |
| 74 Verified-profile rows without URL | Yes | URLs from `speakers_snapshot.json`; Ialenti from Humboldt |
| Record 332 cue credited to all speakers | Yes | B12 credited to Ialenti only |
| "Proposed" tags in figure data | Yes (dots) | Tagged by attribution method |

## Numbers

| Measure | Before | After |
|---|---|---|
| Codings in results | 15,644 | 15,240 (15,644 saved) |
| View B physical/nuclear people (videos) | 41 (84) | 43 (104) |
| View B other field people (videos) | 16 (24) | 18 (26) |
| View B physical/nuclear: models / professional experience | 73% / 61% | 67% / 56% |
| View B climate or bio/eco: published studies | 0% | 25% |
| View A physical/nuclear people (statements) | 51 (110, shared statement counted twice) | 52 (111) |
| View A other field people (statements) | 20 (44) | 21 (47) |
| Physical/nuclear Sustainable statements (people) | 82 (38) | 84 (39) |
| Other field: Sustainable / Conditional / Unsustainable | 26 / 9 / 7 | 26 / 10 / 9 |
| Field not stated statements | 80 | 75 |
| People by group, sum | 565 | 554 (= distinct people) |
| No stated field (people) | 350 | 339 |
| Scientists | 212 | 212 |
| Position decisions / MAXQDA position segments | 270 / 269 | 270 / 269 |
| Low-carbon on Sustainable / Unsustainable segments | 71% / 69% | 70% / 66% |
| Reliability on Sustainable / Unsustainable segments | 41% / 7% | 38% / 7% |
| Waste on Sustainable / Unsustainable segments | 13% / 36% | 11% / 33% |
| Interdisciplinary documents with low-carbon electricity | 100% | 88% |
| Models on Sustainable / Unsustainable segments | 18% / 5% | 18% / 5% (unchanged) |
| Final corpus: verified-profile rows without URL | 74 | 0 |
| Person dots in the figure data | 82 | 84 |

The audit's scratch checkpoint for View B was 43 and 18. The corrected analysis gives the same numbers. In View A, physical/nuclear and other-field counts rise because Laufer (physical/nuclear) and Edwards, Dorfman and Barnes (other field) keep their verified field in videos where it is not stated, so their statements there move out of Field not stated.

## Final eligibility manifest

There are 300 unique videos: 226 retained and 74 replacements. Every evidence cue resolves to a passage in the effective decision stream. A person counts as a scientist in a video under their canonical group. The claimant of the qualifying cue is settled as follows:

| How the claimant is settled | Videos |
|---|---|
| Only verified scientist in the video | 257 |
| Named in the cue passage | 22 |
| Matched by the role described in the passage | 13 |
| Named in the eligibility decision | 3 |
| Still open | 5 |

The six re-screen exceptions the audit lists (321, 339, 343, 377, 386, 438) all resolve.

## Decisions for a human check

- **Claimant not settled** (`Eligibility_Final_Review.csv`):
  - Record 56 B5: Christer or Lawson.
  - Record 98 B5: "research fellow".
  - Record 116 B6: "first professor". Both candidates are physical/nuclear, so eligibility is unaffected.
  - Record 172 at 6:14: Arthur or Chris.
  - Record 256 at 7:04: "keynote", probably Makhijani.
- **Claimants matched by role (13, please confirm):**
  - 52 Wheatley
  - 69 Lovins
  - 132 Stanky
  - 137 O'Brien (topic, not a stated role)
  - 138 Majidi
  - 171 Bowen (topic, not a stated role)
  - 191 Magwood
  - 193 Patricia
  - 198 King and Roberts
  - 236 Yule
  - 237 Quinlan
  - 238 Lyman
  - 264 Franovich
- **Identity:** Verma in record 332 is linked by name only (`Speaker_Discipline_Sources/identity_review.csv`). Barnes in record 79 is settled: the video is on her own channel, as in records 207 and 259.
- **Audio flags:** records 1, 117 and 360 (quotation wording, turn boundaries, name spelling).
- **Credential URLs** (`Credential_Review.csv`): 53 person-URL pairs did not load in the access check. Reachability only; none was removed.
- **Sources checked on 7 Dec 2026:**
  - Humboldt (Ialenti), StarTalk and Illinois (Huff), and ANS (Folse) all load and support the stated credentials.
  - ANS does not name Folse's channel. His link to these videos rests on the earlier verified profile SP001.
  - The webinar description for record 332 could not be read.

## Live copies updated and read back (7 Dec 2026)

- **Google Doc:**
  - 36 prose edits; table cells in Tables 1 to 4 and the Finding 4.5 table; four unit lines; new caveat 5 (Units).
  - Read back: matches `Methodology_Draft_Q1.md` and `Findings_by_Research_Question.md`.
- **Google Sheet:**
  - Final corpus tab, columns H to K (scientists, groups, verification, profile URLs) for 290 rows, and the apostrophe titles of records 26, 80 and 386.
  - Summary now labels 15,644 as the saved inventory and adds 15,240 analysed codings.
  - Read back: all 300 × 14 cells equal `Final_Corpus_300.csv`.
- **Figma (Final 300 page):**
  - Poster: counts, position bars and overlap bars.
  - Dot plot:
    - Laufer and Barnes added.
    - Edwards and Dorfman dots added.
    - Sanchez labelled "Advocate · record 117".
    - Video counts updated.
  - Groups chart: bars, ticks and gap labels.
  - Heatmap: recoloured from analytic codings with the same √ scale.
  - Network: nodes, links and labels.
  - Funnel: "2,436 outside the initial screening; some were considered for replacements".
  - Profile: labelled as the saved inventory.
  - Evidence and role charts: no values changed.
  - Read back: no stale values, no text under 13 px, no overflow.
