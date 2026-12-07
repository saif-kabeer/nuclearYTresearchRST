# Audit fixes: before and after (7 December 2026)

Branch `audit-fixes` from commit `aed0fd7`. The native MAXQDA project, `RST_Review/` and every `Contextual_Review*/` ledger are unchanged: their SHA-256 hashes were checked against a snapshot taken before the work started.

## What reproduced

| Audit finding | Reproduced on aed0fd7 | Fix |
|---|---|---|
| Keyword pass counted in results | Yes. Native IDs 1–1711 match the ledger row for row (1,612 active: 1,477 keyword, 135 assessed, 0 mismatches) | `effective_stream.analytic()` leaves out the 1,477; 15,644 kept as saved inventory |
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
| Codings in results | 15,644 | 14,167 (15,644 saved) |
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
| Low-carbon on Sustainable / Unsustainable segments | 71% / 69% | 67% / 59% |
| Reliability on Sustainable / Unsustainable segments | 41% / 7% | 36% / 5% |
| Waste on Sustainable / Unsustainable segments | 13% / 36% | 9% / 31% |
| Models on Sustainable / Unsustainable segments | 18% / 5% | 18% / 5% (unchanged) |
| Final corpus: verified-profile rows without URL | 74 | 0 |
| Person dots in the figure data | 82 | 84 |

The audit's scratch checkpoint for View B was 43 and 18. The corrected analysis gives the same numbers. In View A, physical/nuclear and other-field counts rise because four people (Magwood, Franovich, Laufer, Verma) and five people (Edwards, Dorfman, Keefer, Hoff, True) keep their verified field in videos where it is not stated.

## Final eligibility manifest

There are 300 unique videos: 226 retained and 74 replacements. Every evidence cue resolves to a passage in the effective decision stream. The claimant is settled as follows:

| How the claimant is settled | Videos |
|---|---|
| Only verified scientist in the video | 266 |
| Named in the cue passage | 16 |
| Matched by the role described in the passage | 12 |
| Still open | 6 |

The six re-screen exceptions the audit lists (321, 339, 343, 377, 386, 438) all resolve.

## For a human check (`Eligibility_Final_Review.csv`, `Speaker_Discipline_Sources/identity_review.csv`)

- **Claimant not settled:**
  - Record 56 B5: Christer or Lawson.
  - Record 98 B5: "research fellow".
  - Record 116 B6: "first professor". Both candidates are physical/nuclear, so eligibility is unaffected.
  - Record 172 at 6:14: Arthur or Chris.
  - Record 191 at 0:03: the passage is by the NEA director general, Magwood. He is not a listed scientist in that video, so the cue may need to move to a Huff or Wanner passage.
  - Record 256 at 7:04: "keynote", probably Makhijani.
- **Name-only identity links:** Barnes (record 79) and Verma (record 332).
- **Audio flags:** records 1, 117 and 360 (quotation wording, turn boundaries, name spelling).
- **Credential URLs:** 49 were blocked, timed out or returned 404 in the access check. None was removed. Ialenti's Cornell page (404) was replaced by the Humboldt page.
