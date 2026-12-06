# Coding brief: replacement records (from 321)

Each replacement video gets a full contextual coding pass, in the same form as earlier batches (for example `../Contextual_Review_106/decisions.psv`).

## Read first
- The codebook definitions are in `../../../HANDOFF.md`, section "Complete imported codebook" (01 Sustainability dimensions, 02 Evidence and knowledge, 03 Legitimation strategies, 04 Sustainability position).
- The code-use notes are in `../../../agents.md`:
  - PUB is only for identifiable studies, reports or surveys.
  - MOD is only for simulations, projections or modelled pathways.
  - EMP is for observations, measurements or experiments.
  - EXP is personal experience used as a warrant. Credentials alone are coded AUTH.
  - MYTH is a narrative that conveys a lesson.

## Input
`blocks/<number>_<video id>.txt`. The first line is the record header. Each further line is one caption block: `B<n> [start time] text`. Read every block in the file before coding.

## Output (one set per video, in `coding/`)
1. `<number>_<id>.psv`, the coding decisions:
   - The first line is a comment: `# <number> <two or three sentences: setting, who speaks and how each speaker is identified>`.
   - Then one line per coded passage: `<number>|B<first>|B<last>|<CODES separated by spaces>|<rationale>`.
   - The rationale begins with the speaker as the captions identify them (for example "Kyle Hill says ..." or "The host says ..."). It then paraphrases the claim in one or two sentences. Short exact caption quotes in single quotes are allowed.
   - Keep the caption wording as it is. Do not repair errors; flag them in the rationale instead (for example "captions 'kefir'").
   - Code abbreviations: CARB REL WASTE SAFE BIO LAND ECON SEC JUST | EMP MOD NUM PUB EXP UNC STD | AUTH RAT MORAL MYTH | SUST COND UNSUST MIX.
   - Code a passage only when it makes a substantive claim about nuclear energy (or its alternatives in comparison). Several codes may apply.
   - Position codes (SUST, COND, UNSUST, MIX) follow the codebook strictly. General support for nuclear alone is not SUST. COND must keep the condition in the passage.
   - Typical density is 6 to 25 passages per video, depending on length.
2. Speaker-affiliation lines go in the same file, after the coding lines. Each has the form `<number>|B<n>|B<n>|<AFF>|Speaker affiliation. <Name as captioned>: <stated role or affiliation> (<how identified: Introduced / Self-introduction / Self-description / Not introduced>)`.
   - AFF is one of ACAD IND GOV NGO MEDIA INDEP POL UNID.
   - Put each line at the block where that speaker is introduced or identifies themself. Use UNID when nobody is introduced.
   - The affiliation comes only from the captions and introductions.
3. `<number>_<id>.eligibility.txt`, five lines:
   - `decision: Eligible | Not eligible`
   - `scientist: <name(s)>`
   - `identity_basis: captions | channel owner | description` (description only when the captions do not name the speaker)
   - `field_stated_in_captions: <field or role as stated, or 'not stated'>`
   - `evidence_block: B<n> <one line: the scientist's own nuclear-sustainability claim>`
   - A video is Eligible only when a named scientist (a researcher, or an engineer with a nuclear or scientific degree or role, in any scientific field; not law or the humanities) discusses nuclear sustainability in their own words. Any dimension, evidence or justification claim counts. A host's framing or an introduction does not.
   - Channel owners already verified: Tyler Folse (T. Folse Nuclear), Kyle Hill, Robert B Hayes, Sabine Hossenfelder, Dr Ben Miles, Rosie Barnes (Engineering with Rosie), Chris Keefer (Decouple) and Simon Clark (Simon Clark).
   - Credentials are checked separately from the eligibility file, so do not search the web.

## Do not
- Do not code introductions, sponsor reads or channel housekeeping as claims.
- Do not attribute a passage to a scientist unless the captions or the turn structure make the speaker clear. If unclear, write "A speaker says ..." and do not use that passage as evidence_block.
- Do not mention how the coding was produced.
