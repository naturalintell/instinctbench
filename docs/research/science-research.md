# Science and research (NAICS 5417)

Science, research administration, scholarly publishing and patents. Built in December 2026.

## 1. Benchmarks that already exist

A survey of 42 named sets, plus seven general science benchmarks, is in the table below in short form. Everything marked **read** was opened and read at the level of the abstract, the dataset card or a passage; nothing was downloaded, and the sizes are the authors' own. Items marked **search only** were seen in a search result and not opened. Licences marked "not found" were looked for and not stated; that does not mean none exists.

**Errors in papers and retraction.** SPOT (83 papers, read), WithdrarXiv (14,000 withdrawn arXiv papers, read), FLAWS (713 pairs, read), ScholScan (1,800 questions, read), PRISMM-Bench (384 inconsistencies, read), Pub-Guard-LLM's PubMed retraction set (12,192 articles, read), a 2025 retraction-prediction study in *Research Integrity and Peer Review* (9,028 articles, read), the statcheck corpus of 688,112 reported test results (read, CC0), and the tortured-phrases sets (read).

**Peer review.** PeerRead (read), NLPeer (read), MOPRD (read), Re2 (read), FMMD (read), SciRepEval (read; its peer-review score and MeSH tasks).

**Claims, citations and references.** SciFact and SciFact-Open (read), SciClaimEval (read), the Citation Integrity corpus (3,063 citations, read), MisciteBench, CiteAudit, CiteTracer, HALLMARK, CiteCheck, CiteME (all read).

**Classifying papers.** BioASQ task a (read), Wild-Time arXiv (172 categories, read), the JARVIS arXiv category task (read), StudyTypeTeller (2,645 abstracts, read), LCSHBench (read).

**Grants.** HIRPCN on 280,683 NSFC proposals (read; no public download found) and a 2026 study scoring 2,267 ESRC and EPSRC applications (read; no public data).

**Patents.** HUPD (read), PANORAMA (read), FiNE-Patents (read), PatentMatch (read), PEDANTIC (read), PILOT-Bench (read), and the USPTO Office Action Research Dataset behind several of them (read).

**Scientific records.** CARE (read), ChemIQ (read), a 1,000-name vertebrate set from VertNet (read), 60,474 GBIF synonym pairs (read), AffRoDB (1,374 affiliation strings, read, CC0), LabSafety Bench (read).

**General science sets people will name**, and why they are not this: GPQA, Humanity's Last Exam, LAB-Bench and LABBench2, ChemBench, AAAR-1.0, BixBench, ScienceAgentBench (all read). They ask exam questions or set an agent a multi-step task; none is a recurring one-step decision with a record for an answer.

Seen in searches and not given a full reading: PaperAudit-Bench, Tampered ML, MMReview, PatRe, PatEx-Gym, IPBench, BIGPATENT, EC-Bench, MolErr2Fix, S2AND, a 2026 BMJ paper-mill classifier, SNSF review-sentence labels, NSF-SciFy, and an IUCN species set.

**What this means for the labels here.** In 13 of the 42 sets a language model wrote, drafted, filtered, parsed or grouped something that feeds the label — among them WithdrarXiv's withdrawal reasons (GPT-4), FLAWS's inserted errors, PANORAMA's and PEDANTIC's parsed examiner letters, and LabSafety Bench's drafted questions. No family here takes a label from a model: every label is a publisher's or an office's own field, arithmetic over printed numbers, an error that code introduced, or a later record.

**Gaps this sector fills.** Three decisions had no open benchmark after one to three searches each: routing a grant to an institute or a review panel (the one large set, HIRPCN, is closed); whether a first award wins a competing renewal; and errors in specimen records, where only rule-based flags exist. Retraction reasons labelled by people, rather than by a model, were also not found. One to three searches is weak evidence, so these are gaps in what was searched, not claims of priority.

## 2. The decisions

**Covered here.** Turning a referee report into an editorial decision and judging how far reviews support a paper's claims (two platforms, two different scales). Deciding whether an error in a paper is the authors' or the journal's. Spotting which of two wordings of a sentence was the one corrected. Choosing papers to check again before relying on them. Checking a p-value against its statistic, and finding printed p-values that cannot be right. Recording why a paper was withdrawn. Filing a preprint under a subject, an article under a study type and a main subject heading. Checking that a stated conclusion matches the results. Routing a grant to an institute, to a review panel, and to a council's evaluation group. Forecasting which first awards win a renewal. Routing a patent application to an examining unit and checking the formalities of its claim set. Finding specimens that need an access and benefit-sharing check, and repairing specimen coordinates. Filing a structure and an enzyme under their class. Linking an affiliation to an organisation identifier.

**Not covered, and why.** Novelty and obviousness over prior art — the decision patent examiners actually spend their time on — needs the search report, which no open Canadian or European source gives in bulk; the open benchmarks for it (PANORAMA, FiNE-Patents) pass their labels through a model. Desk rejection, reviewer assignment and conflict of interest need a journal's private records. Paper-mill detection is not here: Retraction Watch's Paper Mill code is joined to a notice, so an item would ask about the notice, not the paper. Image duplication needs the figures. Animal-welfare and human-subjects approvals, research-security and export-control reviews, and lab chemical hazard labels were considered and left out: none had an open record with a decided outcome that a text item could carry honestly.

## 3. Sources

**Used.** Europe PMC's REST service at `www.ebi.ac.uk` (its robots.txt allows the path and asks for ten seconds between requests, which the code waits); the PubMed Central open-access bucket on AWS, whose terms were read at `registry.opendata.aws/ncbi-pmc`; the Retraction Watch file that Crossref publishes on GitLab (CC0); arXiv's own bulk route at `oaipmh.arxiv.org` (metadata CC0); NIH RePORTER's API (US government work; it asks for at most one request a second); NSERC's award files through `open.canada.ca` (Open Government Licence — Canada); the Canadian Intellectual Property Office's patent files (same licence); GBIF's occurrence API, restricted to records their holders released under CC0; the Research Organization Registry's dump on Zenodo (CC0); the Protein Data Bank's entry index at `files.wwpdb.org` (CC0); UniProt's REST search (CC BY; its `stream` path is disallowed and was not used); and the 2016 MeSH tree from `nlmpubs.nlm.nih.gov` (US government work). Every licence page and robots.txt above was read for this build.

**Two things to know about access.** Europe PMC's own website carries `ai-train=no, use=reference` signals in its robots.txt; the REST host used here, `www.ebi.ac.uk`, carries no such signal, and the articles themselves are CC BY, which is the licence the items rest on. Europe PMC's and GBIF's terms pages answered 403 to this client, so they could not be read; the licence of each record was read from the record instead. The patent office's server omits an intermediate certificate, so verification needs the "RapidSSL TLS RSA CA G1" certificate added to the trust store; the fetch keeps verification on and the extra certificate is noted here so the fetch can be repeated.

**Rejected, with the reason.** `export.arxiv.org`, `ftp.ncbi.nlm.nih.gov`, NCBI E-utilities, `ftp.ebi.ac.uk`, `ftp.uniprot.org`, `api.elifesciences.org` and `data.snf.ch` all disallow automated clients in robots.txt. CORDIS's `/data/` path and UKRI Gateway to Research's `/api` are disallowed. RCSB's `/rest` path is disallowed, so the Protein Data Bank's own file server was used. PatentsView answers 403 and has moved to a portal that needs an account; the USPTO office-action files are no longer served. EPO's linked-data service is disallowed. OpenAlex's API is limited to a shared daily budget without a key, and keys were out of scope. OpenReview blocks automated clients. ExplorEnz states IUBMB copyright with no open licence. Rhea and the NASA Exoplanet Archive carry content signals. ITIS downloads, HSE spreadsheets and `ftp.expasy.org` did not answer. Cochrane was not approached: its reviews are not openly licensed. A CIHR award file returned a non-workbook and was dropped.

**One rule about indexing.** The US National Library of Medicine's indexers worked with a program's suggestions from 2002, and the library moved to fully automatic indexing by mid-2022. Publication types and subject headings are therefore taken only from articles published in 2008–2017 (trial protocols to 2021), and the `label_source` of each of those families says that people assigned the field with a program's help and that for some journals they only reviewed the program's choice.

**Two sources added late.** Percentage families from abstracts alone reached only about 1,100 items, because only 2% of the 67,000 abstracts print a count, a total and a percentage together; sentences from the results of the same articles, taken from the PubMed Central open bucket, raised that to about 1,550. A second late source asks GBIF's gazetteer which country a point falls in, so that each coordinate flag can be checked rather than believed.

**Sources dropped after they were fetched.** The eLife assessment vocabulary (`compelling`, `convincing`, `solid`, `incomplete`) was fetched and a family built on it, then dropped: with the assessment withheld, adjacent levels cannot be told apart from the reviewers' text, and four of six readings disagreed. UniProt enzyme entries were fetched and a subclass family built on them, then dropped when the sector was cut to twenty families; the family was the smallest of the set at 4,615 items.

**Privacy and fairness.** Investigators, applicants, inventors, depositors, collectors and authors are left out of every source at fetch time. Retraction notices have the authors' surnames replaced by `[author]`, using the author column of the Retraction Watch file; the reference list, the editor's signature and the authors of cited works are cut as well, a notice whose text still reads as naming a person is left out altogether, and sentences about who agreed or responded are cut: the questions ask what the record says, not whether a named person behaved badly. Institute and agency names are masked in the grant families so that the answer cannot be read off the text.

**The shared name check.** `python -m instinctbench.private science-research` reads every built item against the US Census Bureau's name lists and reports where a first name stands next to a surname. On the first run 2,523 items of 262,358 held something it reads as a person's name. Each family was read and treated by what the name does there.

| Family | Before | After | What was done |
|---|---|---|---|
| referee_verdict | 344 | 0 | Reports that name the paper's authors, a co-reviewer or a scholar the referee argues with are left out. |
| retraction_reason | 47 | 0 | Notices that name the endorsing editor, a cited author or someone thanked are left out; the publisher's own trading name tripped the check too. |
| paper_later_retracted | 43 | 0 | Items are left out when the retracted paper or its control names anyone, even in an eponym; both halves of a pair go together. |
| nih_institute | 144 | 0 | Abstracts that name the investigator, a collaborator or a core director are left out; the family is capped, so no items were lost. |
| nserc_evaluation_group | 180 | 0 | The same, on the award summaries. |
| correction_by_publisher | 351 | 155 | The people a notice thanks are left out. The 155 that remain are corrections of an author's own name or affiliation: that correction is the published record and is what the question is about, so the name stays. |
| real_corrected_wording | 12 | 12 | The same reason: a corrected name is the record. |
| organisation_name_match | 1,090 | 1,090 | Institutions named after people — Indira Gandhi National Open University, Max Planck, the David Suzuki Foundation. Kept. |
| real_specimen_coordinate_error | 54 | 54 | Place names on specimen labels — the Owen Stanley Range, Santa Mariña, a provincial park named after a botanist. Kept. |
| preprint_subject, study_type, main_mesh_heading, conclusion_agrees, the percentage families, patent_ipc_class, protein_structure_class | 258 | 258 | Eponyms and cited scientists in abstracts: Hailey-Hailey disease, the Roland-Morris questionnaire, the James Webb Space Telescope, Western blot. Kept. |

The drops take the sector from 262,358 items to 261,664. Nothing in the five families above now sets a person's name beside a verdict, a retraction or a funder's choice. The check finds names common in the United States, so names rare there can still slip through, and most of what it does find in this sector is an instrument, a place, an institution or a cited scientist rather than a private person.

## 4. The reading log

Ten test items of every family were read with the answers withheld, answered, and then compared. This is one AI system reading items that the same system's code generated: it shows whether an item can be decided from what it contains, not whether a scientist would agree with the record.

| Family | Read | Disagreed | What the disagreements showed |
|---|---|---|---|
| referee_verdict | 10 | 4 | Every miss was an "approve" read as "approve with reservations". The verdict is the reviewer's own field; the report's tone does not settle it, and the family is kept as a hard one. |
| correction_by_publisher | 10 | 3 | All three were figure or legend errors that the journal filed as a Publisher Correction. A word-frequency baseline (69%) does better than this reading. |
| real_corrected_wording | 10 | 0 | A first reading of an earlier version found an acknowledgement naming people who are not authors and a passage that was only a list of letters; passages about thanks, funding and grants are now left out, and the reading above is of the set as it stands. |
| paper_later_retracted | 10 | 7 | Worse than chance: the paper-mill signs this reading went by (an off-topic machine-learning paper in a medical journal) are shared by the controls, which come from the same journal and year. A word-frequency baseline gets 65%. |
| p_value_for_statistic | 10 | 0 | |
| real_p_value_too_small | 10 | 0 | |
| percent_total_missing | 10 | 0 | The reading did tell apart a total that code removed from a percentage whose base the article never printed; items where any percentage stands outside a count-and-total pair are now left out, so the rule holds exactly. |
| real_percent_error | 10 | 0 | One item counts as a mismatch a percentage that the authors took from another base named in the same sentence. The question asks about the count and total printed with it, so the answer follows, but such items are harder than the rest. |
| retraction_reason | 10 | 1 | Three readings. The first disagreed three times because the curators' codes named a cause the notice never wrote about; the family now takes only notices whose own text writes about the matter, and the third reading disagreed once. |
| preprint_subject | 10 | 0 | |
| study_type | 10 | 2 | A cluster-randomised trial read as observational, and a series of 701 lymphoma diagnoses that the library tagged "Case Reports". |
| main_mesh_heading | 10 | 1 | A paper on time-varying effects in breast-cancer prognosis is indexed under Neoplasm Metastasis; the reading chose Neoplasm Recurrence. |
| conclusion_agrees | 10 | 0 | A first reading found that the flip could leave ungrammatical text ("help to worse understand"); the flipped word must now stand in front of a noun or at the end of a clause. |
| nih_institute | 10 | 1 | An eye-disease project administered by the neurology institute. |
| nserc_evaluation_group | 10 | 1 | Two neighbouring engineering groups. |
| patent_ipc_class | 10 | 1 | Building construction (E04) read for earth drilling (E02). |
| patent_claim_reference | 10 | 0 | Three readings of three designs. The first two found that a rule about claim numbers alone answered most items, and that a Canadian "Use of ..." claim is a kind of its own; both are fixed, and the last reading of five and five agreed throughout. |
| real_specimen_coordinate_error | 10 | 0 | Three readings. The second, of six items, found two whose flag is wrong, both marine records off Argentina; flags are now checked against the facility's gazetteer, and the last two readings, of eight and two items, agreed throughout. |
| protein_structure_class | 10 | 1 | An RNA-only entry read as RNA where the bank files it under ribosome. |
| organisation_name_match | 10 | 0 | |

Twenty families, 200 items read in the sets as they now stand, 22 disagreements, and about 60 items more read in versions that were then changed or dropped. Two families — the retraction forecast and the correction filing — are answered better by a word-frequency baseline than by this reading.

**Added on December 30, 2026, after the models had answered.** `real_percent_error`: the first build read the level of a confidence interval ("11/177, 95% CI"), a year ("In 2006, 66 (21%)") or a neighbouring figure as the percentage to check, so many of its 240 mismatches were none. The rule now drops every pair that can be read in another way, and I read about 120 of the mismatches left while tightening it: 118 mismatches remain, each beside a sentence that fits. `real_specimen_coordinate_error`: 52 "swapped" items whose two readings lie less than 10 degrees apart were left out, because the place may only be across a border. `conclusion_agrees`: code also swapped words that do not carry the finding ("lower extremity", "common hepatic duct"). It now swaps a word only where the sentence states the result with it.

## 5. Limits

- The reading above is one AI system's, not a domain expert's.
- The patent families cover applications numbered 2,800,000–2,899,999 in one country, filed mostly 2013–2018; the claim families cover English claim sets of 5 to 30 claims whose numbering runs without a gap, which leaves out the messiest filings.
- Grant families cover two funders, both in North America. A family on the NIH review panel (study section) was built and then dropped: panels overlap in scope, and after the near-synonyms were removed from the options a careful reading still disagreed with the record four times in ten.
- No family asks whether a record falls on one side of a date. A question of that kind is decided by a single token, the year or the month, so a bag-of-words baseline answers nearly all of it without reading; the build gate counts that as a leak. A specimen family on the day the Nagoya Protocol came into force was built three ways and dropped for this reason, and the "the record does not say" family was moved to percentages, where the removed figure leaves no trace in the words.
- Specimen coordinates: the flags come from GBIF's own automatic check, not from a curator. A reading of six items found two whose flag is wrong: marine specimens off Argentina, where the published point is right and the "repaired" point falls in the Southern Ocean, because South Georgia carries an Argentine claim in the gazetteer. Every flag is now checked against the facility's own gazetteer — the published point must fall outside the country on the label and the repaired point inside it — and records whose points fall in no country at all are left out. The published values were read back one record at a time, so the family is small.
- One in five families holds between 1,500 and 5,000 items: the two percentage families, the retraction-reason family, the specimen family and the two correction families. Each is limited by how many records carry what the question needs, not by the fetch.
- The retraction-reason family is answered to 93% by word frequency alone. That is the task rather than a leak: a notice that gives a reason must write about it, and the family measures whether a model reads the stated reason into the right code. A model that cannot beat 93% there has learnt nothing the words do not already give.
- Three quarters of the NSERC items carry no date, because the award records give only a fiscal year for part of the file.
- The build gate reports that "the right option is the longest in 100% of items" for the p-value family. Every option there is printed to the same number of decimals, so all four are the same length and the length says nothing; the gate counts a tie as longest. The fix is to count only options that are strictly longer than the rest.
- The items ask about records, not about laboratory practice. Nothing here measures whether a model can read a figure, follow a protocol or judge safety.

**Added on December 30, 2026, after the models had answered.** `patent_claim_reference`: code took "the light source of claim 1" as a sound reference although claim 1 was a method for modulating a light source. It now compares what the two claims are about, the word before the first preposition.

**Names after a title, December 30, 2026.** The shared name check did not see a surname after a title ("Dr. Miller") or a name written surname first ("Smith, Mary J"). A second check, `private.titled`, now leaves such records out of the kinds where a name would stand beside a verdict, a complaint, an accident or a funding decision: `referee_verdict` (126 items), `retraction_reason` (9), `paper_later_retracted` (8), `nih_institute` (152) and `nserc_evaluation_group` (134, both replaced by others). It works by pattern, so a rare form can still slip through.
