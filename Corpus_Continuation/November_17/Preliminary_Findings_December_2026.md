# Scientists on YouTube and the sustainability of nuclear energy

## Methods and preliminary findings (draft, 4 December 2026)

Draft for discussion. The figures are descriptive. Speaker attributions and discipline labels still need human review and audio checks, so the patterns below are provisional and are not tested statistically.

### Methods

**Corpus.** The continuation corpus holds 300 YouTube videos, each imported into MAXQDA as one caption-based document. All 300 documents were coded with a fixed codebook in five groups: sustainability dimensions (9 codes), evidence and knowledge (7), legitimation strategies (4), sustainability position (4) and speaker affiliation (8). The project holds 16,590 codings. Each coding links a caption passage to a written rationale, recorded in the batch decision files.

**Position coding.** A position code (Sustainable, Conditional sustainability, Unsustainable, Unclear or mixed) is assigned only where a speaker gives an explicit overall evaluation of nuclear power. Favourable or critical remarks about a single dimension, such as cost or waste, are coded under that dimension and do not receive a position code. 119 of the 300 documents contain at least one position code, giving 250 position segments.

**Speakers and disciplines.** Speakers were identified only from the captions and on-screen introductions, never from the channel or the video title. Earlier verified profile records were used where they existed. The resulting table lists 587 speaker rows. Each speaker was then assigned a discipline group (Physical/nuclear, Climate, Biological/ecological, Interdisciplinary, Other field, Field not stated), a role and a confidence level (verified profile, stated in the video, or implied by role). Counting unique persons, the groups are Physical/nuclear 71, Climate 6, Biological/ecological 6, Interdisciplinary 4, Other field 46 and Field not stated 390.

**Linking positions to speakers.** Each position segment was linked to the speaker who makes the evaluation. 152 of 254 position decisions were linked directly, because the speaker is the only one in the video (68) or is named in the coding rationale (84). A further 87 were linked through a role description (60) or a preceding introduction in the captions (27). These are proposals and are listed for review in `Attribution_Review_Sheet.csv`. Thirteen remain unresolved and two are shared by several speakers.

**MAXQDA analysis.** Discipline counts were added to MAXQDA as document variables, including `scientist_groups_present`. The analysis used the MAXQDA Crosstab (all codes against `scientist_groups_present`) and the Code Relations Browser (intersections of all codes within a segment). The exports and notes on reading them are in `MAXQDA_Analysis_Exports/`.

### Preliminary findings

**1. Most identifiable scientists are from physical and nuclear fields.** Of the 133 people with a stated or verified field, 71 are in physical or nuclear science and engineering. Climate, biological and interdisciplinary researchers together number 16. Most speakers (390) do not state a field in the video. Any comparison between groups therefore rests on few people outside the physical and nuclear group.

**2. Physical and nuclear speakers mostly evaluate nuclear power as sustainable.** Of the 74 position segments attributed to physical and nuclear speakers, 61 are Sustainable (30 different speakers), 6 Conditional, 4 Unsustainable (one speaker) and 3 Unclear or mixed. In the MAXQDA crosstab, documents with a physical or nuclear scientist contain 86 Sustainable and 9 Unsustainable segments.

**3. Negative evaluations in the scientist groups come from a few people.** All 7 position segments from interdisciplinary speakers are Unsustainable, from two people, including M. V. Ramana. The 4 Unsustainable climate segments come from one person, Mark Jacobson. The biological and ecological group is split (3 Sustainable from three people, 3 Unsustainable from one). These groups are too small to support claims about disciplines; the pattern describes individual speakers.

**4. Sustainable and Unsustainable evaluations draw on different dimensions.** Low-carbon electricity is the most common dimension in both (72% of Sustainable and 75% of Unsustainable segments). Reliability appears in 41% of Sustainable segments but only 7% of Unsustainable ones. Radioactive waste shows the reverse (12% against 39%), as do justice and intergenerational impacts (20% against 30%). Economic viability is common on both sides (45% and 57%). Speakers on both sides therefore agree that carbon matters, but weigh it against different criteria.

**5. Conditional evaluations centre on waste, safety and uncertainty.** Conditional segments most often overlap with economic viability (59%), safety and health (50%), radioactive waste (41%) and uncertainty and limitations (27%). These are the issues on which the conditions are set.

**6. Legitimation differs less than content.** Authorization (appeals to expertise or institutions) overlaps about a third of both Sustainable (34%) and Unsustainable (31%) segments. Moral evaluation is more common in Unsustainable segments (21% against 12%), and mythopoesis (narratives with a lesson) in Sustainable ones (14% against 3%).

### Limitations

- Captions are machine-generated, and names and numbers are often wrong in them. Quotations keep the caption wording, and corrections are flagged.
- Speaker attribution rests on captions without audio verification. Role-based and context-based attributions need human review.
- Speakers who recur across many videos weigh heavily in segment counts, since one person can appear in up to 34 videos.
- The groups outside physical and nuclear fields have between 4 and 6 people each.
- Segment counts depend on video length and format, so panels and lectures contribute more segments than short clips.

### Next steps

1. Review the 102 proposed attributions in `Attribution_Review_Sheet.csv` against the audio.
2. Settle the provisional speaker profile behind six rows (Dr Adi Paterson).
3. Repeat the comparison counting each speaker once, to remove the effect of repeated speakers.
4. Decide the open questions in `RST_Questions_Draft.md`.
