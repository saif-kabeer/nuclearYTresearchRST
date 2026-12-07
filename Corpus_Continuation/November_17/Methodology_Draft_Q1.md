# Methodology (draft, 4 December 2026)

Draft written in the structure used by recent journal articles, nine of ten in Q1 journals, that report MAXQDA-based qualitative content analysis (see Appendix A). Figures come from the MAXQDA project and the analysis files in this folder.

## 3. Materials and methods

### 3.1 Research design

The study uses a qualitative content analysis with a descriptive quantitative layer (Kuckartz & Rädiker, 2019; Mayring, 2014). It follows designs in which coded segments are linked to actor metadata so that framings can be compared across actor groups (Ohlendorf et al., 2023; Nowack et al., 2025; Drexler et al., 2022). The theoretical frame combines epistemic cultures (Knorr Cetina, 1999), which leads us to expect discipline-specific ways of defining and warranting sustainability, with van Leeuwen's (2007) four legitimation strategies: authorization, rationalization, moral evaluation and mythopoesis. The study analyses communicated claims. It does not assess whether nuclear energy is sustainable.

The four research questions are:

- **RQ1.** What dimensions of sustainability do physical/nuclear, climate and biological/ecological scientists emphasise when communicating about nuclear energy?
- **RQ2.** What types of scientific evidence and epistemic resources do different scientific communities use to construct claims about nuclear-energy sustainability?
- **RQ3.** How do scientists from different epistemic communities use legitimation strategies to support, qualify or challenge nuclear-energy sustainability?
- **RQ4.** How does disciplinary affiliation shape the construction of nuclear energy as sustainable, conditionally sustainable or unsustainable?

### 3.2 Data collection and sampling

YouTube was chosen because it is a major venue where scientists address lay audiences directly, in lectures, interviews, panels and explainer formats. Videos were collected with the YouTube Data API v3 in October 2026 using 26 English search queries. Each query was run in relevance order for up to five result pages and restricted to uploads between 1 January 2021 and 17 October 2026 (UTC). Every query paired "nuclear energy" or "nuclear power" with a sustainability term, so that each dimension of the coding frame and the presence of scientific voices were searched for explicitly. The searches returned 4,273 hits, or 2,944 unique videos after duplicates were removed by video ID (1,329 duplicate hits, 31.1%).

The queries, by category, were: general sustainability ("nuclear energy sustainability", "is nuclear power sustainable"); environmental impact ("nuclear power environmental impact"); climate change ("nuclear energy climate change", "nuclear power carbon emissions", "nuclear energy net zero", "nuclear power life cycle assessment"); comparisons ("nuclear power versus renewable energy", "nuclear energy renewable energy debate"); safety and risk ("nuclear reactor safety", "nuclear energy risk assessment"); waste ("nuclear waste management", "nuclear waste long term storage"); economics ("nuclear power economics", "nuclear energy cost benefit", "nuclear power construction costs"); energy security ("nuclear energy energy security"); social sustainability ("nuclear power social acceptance", "nuclear energy public opinion", "nuclear power environmental justice"); scientific voices ("nuclear energy scientists debate", "nuclear power scientists explain", "nuclear energy engineering experts", "nuclear power environmental scientists", "nuclear energy climate scientists"); and energy policy ("nuclear power energy transition").

Screening had three stages (Figure 1). First, titles and descriptions were checked for the topic and for the possible participation of a scientist, and uncertain cases were advanced to full review rather than excluded. At this stage 508 videos were assessed individually: 300 were shortlisted, 92 were excluded and 116 were held as uncertain. The remaining 2,436 candidates were not assessed individually at this stage; part of this pool was screened later for replacements (below). The corpus is therefore a ranked, query-derived sample and not an exhaustive record of YouTube. Second, the full captions of each shortlisted video were reviewed for an identifiable speaker and at least one attributable claim about nuclear-energy sustainability.

A shortlist of 300 unique videos was drawn. Twenty of the first 300 had no usable English transcript (15 exports could not be retrieved and five were in other languages), so twenty replacements (records 301 to 320) were drawn from the same source pool, with the reasons for each recorded. All 300 were coded before the final eligibility check described below.

Third, every video was checked for eligibility. A video was kept only if at least one speaker was a verified scientist (section 3.3) who discusses nuclear-energy sustainability in their own words: any coded claim about a sustainability dimension, a piece of evidence or a justification counts, while a host's framing or an introduction does not. Of the 300 coded videos, 226 met this rule. The other 74 were set aside: 68 had no speaker who could be verified as a scientist, four had no coded passage, and in two the only verified speaker was a host who did not argue a point. They remain in an archived project as part of the audit trail.

The 74 places were filled from the same source pool. The 1,146 unused candidates of three minutes or more were screened by title, description and channel. Because that pool held too few eligible videos, clips of one to three minutes with a verified scientist were also admitted. In all, 135 candidates (records 321 to 455) were read in full, coded and checked against the same eligibility rule. Seventy-four met it: 64 from the three-minute pool and 10 clips of one to three minutes. The other 61 were set aside: in 49 no speaker could be verified as a scientist, and in 12 the scientist did not discuss nuclear-energy sustainability in a passage attributable to them. The reason for each selection and rejection is recorded. The final corpus is 300 videos, each imported into MAXQDA as one caption-based document. Captions were archived as text with cue start times, so every coded passage can be traced to a timestamp in the video. Like Karki et al. (2025), we kept a record of every exclusion. Unlike that study, we did not use view or comment thresholds, because the aim is to capture scientific communication rather than audience reach.

![Figure 1](../../Journal_Figures/Figure1_study_flow.png)

**Figure 1. Study flow.** (a) Selection of the 300 videos, from search results to the final corpus; side boxes give the videos set aside at each stage and the reason. (b) Coding and analysis steps. Counts are videos unless stated.

Video length varies widely. The 99 videos with more than 10,000 words hold 54% of all codings and 59% of all position segments. The 59 videos under 1,000 words make up a fifth of the corpus but hold only 4% of position segments. Format (single speaker, interview, panel) is therefore recorded and taken into account when reading the results.

### 3.3 Speaker identification and discipline classification

Speakers were first identified from what the captions and on-screen introductions state. Where the captions did not name the speaker, the video description or the channel's own About page was used to establish who was speaking, for example the owner of a single-presenter channel. Channel names and video titles were never used as evidence of a speaker's field. Where automatic captions garble a name, the caption wording is kept and marked "(caption wording)".

A speaker counts as a scientist when their field is stated in the video or proven by an external profile: an institutional page, ORCID or Google Scholar record, or a publication record. Each external profile is stored with its URL and with the link that ties it to the video, such as an affiliation given in the captions, because garbled caption names make same-name matches unsafe. Researchers count in any scientific field, and so do engineers with a scientific or nuclear degree or role. Regulators and science communicators count only when they hold a science or engineering qualification. Law, philosophy, ethics and history are recorded as a separate non-science group.

Each person was assigned one discipline group: Physical/nuclear, Climate, Biological/ecological, Interdisciplinary, Other field (another science, including medicine, engineering and the social sciences), Non-science field, or Field not stated. Each assignment records its basis: stated in the video, implied by the speaker's stated role, or verified against an external profile. Across the 300 videos the speaker table lists 717 speaker rows for 554 people. Counting unique persons, the scientist groups contain 119 (physical/nuclear), 9 (climate), 8 (biological/ecological), 5 (interdisciplinary) and 71 (other field), 212 scientists in all; 3 people are in the non-science group and 339 have no stated field. A person's group is the field stated in one of their videos or proven by a profile. For 11 people that field is stated in some videos and not in others; it is carried to the other videos after a check that each video names the same person, in nine cases through the same organisation or post (`Speaker_Discipline_Sources/identity_review.csv`). Document variables keep the evidence in each video, so a document counts in a group only when that video states or links the field. The field of 103 scientists rests on an external profile; for the rest it is stated in the video or implied by their stated role. Each speaker also received a role code (for example academic, government official or regulator, industry, advocacy group). Following Nowack et al. (2025) and Kinski and Ripoll Servent (2022), these attributes were stored as MAXQDA document variables, so that codes could be cross-tabulated by group.

### 3.4 Coding frame

The coding frame was built deductively from the research questions and the literature, and then refined inductively during a pilot. This combined approach is standard in the studies reviewed (Drexler et al., 2022; Müller & Kruse, 2021; Nowack et al., 2025; Sabbe & Parotte, 2026). The frame has five main categories and 32 subcategories:

| Main category | Subcategories | Source |
|---|---|---|
| Sustainability dimensions (RQ1) | Low-carbon electricity; Reliability; Radioactive waste; Safety and health; Biodiversity and ecosystems; Water and resource use; Economic viability; Energy security and resilience; Justice and intergenerational impacts | Sustainability assessment literature on nuclear energy |
| Evidence and knowledge (RQ2) | Empirical observations and experiments; Models and scenarios; Statistics and quantitative comparisons; Published studies and assessments; Professional experience; Uncertainty and limitations; Standards of evidence and disciplinary boundaries | Epistemic cultures (Knorr Cetina, 1999) |
| Legitimation strategies (RQ3) | Authorization; Rationalization; Moral evaluation; Mythopoesis | van Leeuwen (2007) |
| Sustainability position (RQ4) | Sustainable; Conditional sustainability; Unsustainable; Unclear or mixed | Developed for this study |
| Speaker affiliation | Eight affiliation types | Developed for this study |

Each subcategory has a written definition, inclusion and exclusion rules, and an anchor example, stored in the MAXQDA code memos (as in Ohlendorf et al., 2023). Two rules matter most for interpretation:

- A position code is assigned only when a speaker gives an explicit overall evaluation of nuclear power. A favourable or critical remark about one dimension, such as cost, is coded under that dimension and receives no position code.
- A legitimation code is assigned only when the strategy works as a justification in context. An expert's name mentioned in passing is not coded as authorization.

### 3.5 Coding unit and procedure

The coding unit is a claim attributed to a speaker: a passage containing one evaluative or justificatory statement, with enough surrounding captions to establish the speaker and the rationale. This is close to the "semantic statement" unit of Drexler et al. (2022) and the statement-per-actor unit of Kinski and Ripoll Servent (2022). One passage can carry several codes when the claim warrants them, which is what allows codes to be analysed for co-occurrence.

Coding was done in batches over the full available captions of each video. For every passage the coder recorded the caption wording, the cue start, the speaker attribution and its evidence, and a written rationale for each code. Decisions were kept in batch decision files outside MAXQDA and then imported into the project through MAXQDA's Teamwork exchange, as was done for the coded segments of Bez et al. (2025), which were each linked to metadata. After every import, a read-only comparison confirmed that the project matched the decision files exactly. An earlier keyword-based indexing pass is still in the project. Its 1,477 codings are identified one by one against the import ledger (`RST_Review/Coding_ledger_all_imported.csv`). Contextual imports left out text that already held the same code, so where a contextual passage covered a keyword hit, the earlier coding became part of that passage; 1,073 keyword codings lie inside contextual passages of the same code and are kept. The other 404 were not confirmed by contextual review and are left out of the results. The final project holds 300 documents and 15,644 codings (the saved inventory); the results use the remaining 15,240 contextually assessed codings.

Linking positions to speakers was a separate step. Of 270 position decisions, 175 were linked directly, either because the speaker is the only one in the video (54) or because the rationale names them (121). A further 81 were linked through a role description (56) or a preceding introduction in the captions (25); the method of each link is recorded in `Position_Speaker_Attribution.csv`. Twelve remain unresolved and two are shared by several speakers.

### 3.6 Analysis in MAXQDA

The analysis used four MAXQDA functions. These are the functions most often reported by the studies reviewed.

1. **Document variables** held each video's discipline groups (`scientist_groups_present`), speaker roles and format.
2. **Crosstab** compared code frequencies across `scientist_groups_present` (RQ1 to RQ3). Its cells count coded segments. The share of documents in each group that contain a code was calculated separately, by counting each code once per document.
3. **Code Relations Browser** counted co-occurrences of all codes within the same segment. The same overlap rule was recalculated without the keyword pass for the reported figures. Overlap between position codes and dimension, evidence and legitimation codes shows which reasons accompany each evaluation (RQ4). Kinski and Ripoll Servent (2022) and Ohlendorf et al. (2023) use the same logic of crossing codes with actor attributes.
4. **Retrieved Segments and Summary Grids** were used to read all segments behind each pattern before interpreting it, and to select illustrative quotations.

Exports from the Crosstab and the Code Relations Browser are in `MAXQDA_Analysis_Exports_v2/`. Counts are descriptive. Because the climate, biological/ecological and interdisciplinary groups have between five and nine people each, no significance tests were run. Results are reported both by segment and by number of different speakers, so that one prolific speaker cannot pass as a group pattern. Every table states its unit. Position totals differ by unit: 270 position decisions in the decision files and 269 position segments in MAXQDA, because in record 66 six Sustainable decisions are held in four codings and in record 127 one Unsustainable decision is held in two.

### 3.7 Trustworthiness and reliability

The reviewed studies take two routes to reliability: an intercoder agreement statistic (Kinski & Ripoll Servent, 2022; Drexler et al., 2022; Karki et al., 2025) or consensus and audit procedures (Ohlendorf et al., 2023; Diaconeasa et al., 2021; Bähr & Fliaster, 2023; Ruth et al., 2021). This study takes the second route:

- a complete audit trail, in which every code has a recorded rationale and caption timestamp;
- written code definitions with anchor examples;
- read-only verification of every import against the decision files;
- a record of the method behind every speaker attribution, so that the basis of every attribution can be traced.

Coding was done by a single coder, so no intercoder agreement statistic is reported. This is a limitation. The audit trail is meant to offset it: every coding decision can be traced to its caption wording, timestamp and rationale, and can therefore be checked by others. Each attribution, including the 81 that rest on a role description or an introduction in the captions, is labelled by method in Position_Speaker_Attribution.csv.

### 3.8 Ethics and data handling

All videos are publicly available. Speakers are named only where they appear in a public professional capacity. Quotations reproduce the caption wording, with corrections flagged, and no personal data beyond what speakers state in the videos is recorded. The study involves no participants, so ethics committee review was not required.

---

## Appendix A. Ten studies used as models

All ten were checked in the full text to confirm that MAXQDA was used, except where the note says otherwise. Journal quartiles were checked on Scimago (SJR 2025, best quartile across the journal's subject categories) on 5 December 2026. Studies 1 to 9 are in Q1 journals. Study 10 is not: the Journal of Science Communication is Q2 (Communication). It is kept, and cited as a Q2 source, because it is the only model from the science-communication field.

| # | Study | Journal | Data | What we took from it |
|---|---|---|---|---|
| 1 | Ohlendorf, Löhr & Markard (2023) | Environmental Innovation and Societal Transitions 47, 100692. doi:10.1016/j.eist.2023.100692 | 179 newspaper articles, 614 passages by 139 actors (hydrogen, Germany) | Actor-attributed passages; inductive codebook in iterations (Kuckartz); code definitions kept as MAXQDA memos; team cross-checks instead of kappa |
| 2 | Bez et al. (2025) | Energy Research & Social Science 130, 104398. doi:10.1016/j.erss.2025.104398 | South African coal coverage; topic models plus MAXQDA thematic coding | Coded segments linked to date and outlet metadata; MAXQDA used to validate automated results |
| 3 | Sabbe & Parotte (2026) | Science as Culture. doi:10.1080/09505431.2026.2666078 | 25 interviews with SMR engineers and physicists | Nuclear-specific; deductive and inductive coding in MAXQDA; disciplinary background shapes expectations |
| 4 | Kinski & Ripoll Servent (2022) | Politics and Governance 10(3), 251–263. doi:10.17645/pag.v10i3.5479 | European Parliament climate debates | Coding unit = one claim per speaker; speaker metadata merged as variables; two coders and a reliability test |
| 5 | Drexler et al. (2022) | Energy, Sustainability and Society 12, 50. doi:10.1186/s13705-022-00374-0 | 325 documents from industry, science, media and politics | Deductive–inductive categories; semantic statements as coding units; intercoder reliability reported; actor-group comparison including scientists |
| 6 | Müller & Kruse (2021) | Environmental Policy and Governance 31(5), 546–559. doi:10.1002/eet.1954 | 267 sector-journal articles | Mayring's content analysis; coding questions per category (Entman); MAXQDA 2018/2020 |
| 7 | Nowack, Grethe & Petrick (2025) | Agriculture and Human Values 42(4), 2759–2771. doi:10.1007/s10460-025-10776-3 | 49 policy documents from 5 actor groups | Literature-derived frames plus data-driven frames (Mayring deductive application); actor groups assumed to share frames |
| 8 | Diaconeasa et al. (2021) | Environmental Communication. doi:10.1080/17524032.2021.1999295 | 2,155 newspaper articles, four countries | Second coder audits the first coder's work and disagreements are settled by consensus (MAXQDA used for the German subset) |
| 9 | Bähr & Fliaster (2023) | Business Strategy and the Environment 32(2), 920–935. doi:10.1002/bse.3082 | Interviews and documents, seven energy firms | Lincoln and Guba trustworthiness criteria; open coding into first- and second-order themes in MAXQDA Plus 2020 |
| 10 | Ruth et al. (2021) | Journal of Science Communication 20(04), A09. doi:10.22323/2.20040209 | Faculty survey and 13 interviews on science communication | Science-communication field; a priori codes from theory; audit trail, memos and peer debriefing in MAXQDA 2018 |

Additional YouTube-specific model, not counted in the ten because its journal is Q2 on Scimago (SJR 2025, Communication; Social Sciences (miscellaneous)): Karki et al. (2025), "Pork production on YouTube: frame and sentiment analysis", *Frontiers in Communication* 10, 1557633. doi:10.3389/fcomm.2025.1557633. It reports a documented video-selection funnel, two coders on a 10% subsample, and MAXQDA 24.

## Appendix B. Method references to add to the bibliography

- Knorr Cetina, K. (1999). *Epistemic cultures: How the sciences make knowledge*. Harvard University Press.
- Kuckartz, U., & Rädiker, S. (2019). *Analyzing qualitative data with MAXQDA: Text, audio, and video*. Springer.
- Lincoln, Y. S., & Guba, E. G. (1985). *Naturalistic inquiry*. Sage.
- Mayring, P. (2014). *Qualitative content analysis: Theoretical foundation, basic procedures and software solution*. Klagenfurt. (SSOAR open access.)
- van Leeuwen, T. (2007). Legitimation in discourse and communication. *Discourse & Communication*, 1(1), 91–112.
- VERBI Software. (2026). *MAXQDA Analytics Pro* (release 27) [Computer software]. VERBI Software.
