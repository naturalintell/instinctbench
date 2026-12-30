# Cybersecurity

Written 30 December 2026. 22 kinds of decision in 5 areas, about 252,000 items, ten sources from eight publishers.

## 1. Existing benchmarks

Seen as excerpts of the paper, the repository or the dataset card in search results on 30 December 2026. None was read in full. "Not found" means that the excerpt did not say.

| Benchmark | Size | What it asks | Who made the answers | Licence | Weakness for our purpose |
|---|---|---|---|---|---|
| [CTIBench](https://github.com/maveryn/cti-bench) (NeurIPS 2024) | 4,610 items, plus 1,000 from 2021 | Knowledge questions, weakness type, CVSS vector, attack techniques, naming the attacker | NVD and MITRE fields for three tasks; how the 2,500 knowledge questions were written: not found in the excerpt | Not found | 60 items for techniques and 50 for attackers; free-text answers, no probabilities |
| [AthenaBench](https://arxiv.org/abs/2511.01144) (ACSAC workshop 2025) | 8,100 items | The same, plus choosing a mitigation | NVD and MITRE fields. GPT-5 wrote the 3,000 knowledge questions and rewrote the scenarios of three other tasks | Not found | A model wrote part of the questions |
| [SEvenLLM](https://arxiv.org/abs/2405.03446) | 1,300 test items, about 90,000 for training | 28 tasks on incident reports | A model generated instructions and answers | Not found | Model-written answers |
| [Typed Decisions for Cybersecurity](https://huggingface.co/datasets/ericlewis/cybersec-typed-decisions) | 1,452,257 records with 6,259,789 decisions, 16 subsets | CVSS parts, advisories, crash triage, documentation routing | Mostly converted from another dataset; 95 patch reviews by the ARVO authors | Mixed | The closest in form. Larger than this sector. Mostly tagging of the same CVE records, no forecasts seen, no comparison of fast and slow models seen |
| [Delvix Cyber Decision Benchmark](https://huggingface.co/datasets/DelvixAI/Delvix-Cyber-Decision-Benchmark) | 2,523 states, 14,538 decisions | Alert and phishing triage, option order, injected prompts | Built from Sigma rules and templates | Non-commercial | Made by the seller of the model it ranks |
| [SALAD](https://github.com/nutthakorn7/SALAD-SOC) | 2,778,424 alerts | Alert triage | Fixed rules over two network datasets | CC BY 4.0 | Its own page says since November 2026 that it "is not a valid measure of model skill": the answer leaks into the input |
| [SecAlertBench](https://github.com/Dxsssu/SecAlertBench) | 8,322 alerts of three companies | Attack or not | Annotation; by whom: not found | Not found | The best public set of real alerts that we saw. One question only |
| [ORACLE](https://doi.org/10.5281/zenodo.23092471) | About 60,000 questions on 15,041 log windows | Tactic, urgency, severity, response | Corpus labels, playbook rules, keywords | CC BY-SA 4.0 (preprint) | Part of the data is synthetic |
| [typed-decisions, security_incidents](https://huggingface.co/datasets/LocalLLaMA/typed-decisions) | 400 cases | Close, investigate or contain | A model, three times per case | Apache-2.0 | Model-written cases and answers |
| [PrimeVul](https://github.com/DLVulDet/PrimeVul) (ICSE 2025) | 6,968 vulnerable and 228,800 harmless functions | Is this function vulnerable? | Fix commits checked against NVD | Not found | Its authors found 24% to 60% correct labels in most earlier sets, and 86% to 92% in their own |
| [CyberGym](https://arxiv.org/abs/2506.02548), [SEC-bench](https://arxiv.org/abs/2506.11791), CVE-Bench ([exploit](https://proceedings.mlr.press/v267/zhu25i.html), [repair](https://aclanthology.org/2025.naacl-long.212/)) | 1,507; not found; 40; 509 | Reproduce, exploit or repair a flaw | Running the code | Not found | Agent tasks of many steps, not single decisions |

What this sector adds: 22 decisions instead of one to six, forecasts settled by later records, errors planted by code, and the same items for fast and slow models. What it does not add: real alerts from a security operations center. None with an open licence and an answer that no rule or model made was found.

## 2. Decisions and families

| Step | Who | Family |
|---|---|---|
| Rate a new flaw | Vulnerability analyst | `flaw_severity`, `flaw_access_needed`, `flaw_weakness_type`, `vendor_severity_rating` |
| Decide what to patch first | Vulnerability manager | `flaw_exploited_later`, `flaw_attack_automatable`, `vendor_fix_shipped` |
| Check a tracker entry or a score | Vulnerability analyst | `cvss_score_matches_vector`, `inventory_entry_matches_flaw` |
| Match notices, merge duplicates | Product security team | `same_flaw_in_vendor_notice`, `advisory_is_duplicate` |
| Is our version affected, and what do we install? | Developer, operations | `installed_version_affected`, `advisory_names_fixed_version` |
| Name the technique behind an act or a rule | Threat analyst, detection engineer | `attack_technique_of_act`, `detection_rule_technique` |
| Choose a defense | Security architect | `defense_for_technique` |
| Audit a system | Auditor, system owner | `audit_finding_category`, `setting_passes_audit`, `audit_finding_fix`, `control_behind_test` |
| Record a breach | Privacy officer | `breach_type`, `breach_data_location` |

Not covered: alert triage on real alerts, phishing mail, malware verdicts, access requests, secrets in code, vendor questionnaires. For the first three we found no open source whose answer was not made by a rule or a model. The others we did not search.

## 3. Sources

| Source | Publisher | Licence | Rows | Field behind the answer |
|---|---|---|---:|---|
| `nvd-cve`, 2016 to 2026 | NIST | Public domain; CVE terms of use | 357,685 | CVSS vector and score, weakness type, CISA's "automatable" |
| `cisa-kev` | CISA | CC0 | 1,874 | Date added to the catalog |
| `github-advisory-database` | GitHub | CC BY 4.0 | 39,014 | Affected ranges, fixed version, withdrawal and original |
| `red-hat-security-data` | Red Hat | CC BY 4.0 | 65,052 | Severity, title, security updates |
| `mitre-attack` | MITRE | ATT&CK terms of use | 22,645 | Technique of a procedure example, mitigation |
| `mitre-cwe` | MITRE | CWE terms of use | 985 | Names of weakness types |
| `splunk-security-content` | Splunk | Apache-2.0 | 2,267 | Technique of a detection rule |
| `nist-sp800-53` | NIST | Public domain, CC0 | 8,655 | Control of an assessment statement |
| `disa-stig-library`, October 2026 | DISA | US government work | 19,869 | Severity category, check, fix |
| `hhs-breach-portal` | HHS | US government work | 8,203 | Type and location of the breach |

Names of the organizations in the breach reports are removed when the source is read.

Rejected:

- UK ICO incident data: behind a bot check.
- CCADB: `robots.txt` disallows everything. One page had been fetched before we read that file. Nothing from it was kept.
- Washington State breach data: no licence stated.
- CISA industrial advisories (CSAF): their own notice says that they were extracted from unstructured text and may contain errors.
- DISA's list of control items: the address returns 404.
- Sigma rules: the licence asks for the rule authors' names with every use.
- EPSS: a model's score, so not an answer.
- GitHub's "withdrawn" as a forecast: most withdrawals are duplicates, so it became `advisory_is_duplicate`.

## 4. Reading log

An AI system (Claude) read the items, not a security professional. It read 7 to 12 test items of every family, about 230 in all, with the answers shown after the questions. Families that changed were read again, except `control_behind_test`, `setting_passes_audit`, `inventory_entry_matches_flaw` and `flaw_exploited_later`, which did not change after they were read.

In eight items the publisher's answer looked doubtful. They were kept, because no model may correct a label:

- `flaw_attack_automatable`, 3 of 10: marked automatable although the attacker needs an account or a victim's click.
- `flaw_weakness_type`, 2 of 10: a skipped policy check filed under "signature not verified"; a crash through crafted SQL filed under SQL injection.
- `vendor_severity_rating`, 1 of 10: a title that says "high impact", rated moderate.
- `breach_type`, 1 of 10: a "cyberattack" filed under unauthorized access.
- `defense_for_technique`, 1 of 12: two measures fit the advice equally well.

What reading and the checks changed:

- `advisory_names_fixed_version`: "The advisory does not say" was right for 47% of the items, so guessing it paid. Now it is right for 23% of the test items; a blind guess among five options gets 20%. A version that the text also names as a fix no longer appears as a wrong option.
- `attack_technique_of_act`, `detection_rule_technique`, `defense_for_technique`: wrong options were random names. They now mix similar and common ones.
- `advisory_is_duplicate`: titles gave the answer away. They are withheld, and each package gives at most 60 pairs.
- `vendor_severity_rating`, `vendor_fix_shipped`, `same_flaw_in_vendor_notice`: one browser and one kernel gave a large part of the items. Each product is now capped.
- `cvss_score_matches_vector`: our formula agrees with all 431,364 scores printed in the NVD and vendor records that we checked, so there are no real errors to use. All errors in this family are planted.

## 5. Limits

- Many descriptions are too short to settle the severity. The question asks what the publisher decided, not what is true. No model can reach 100%.
- Most text is public and old. Models have seen it. Items dated July 2026 or later are marked, and there are about 50,000 of them.
- `flaw_exploited_later`: "no" means not in CISA's catalog on 30 December 2026. A flaw can be exploited without being listed.
- `vendor_fix_shipped`: "no" also covers products that were not affected.
- `installed_version_affected`: the installed version is made up by code. Some of these versions were never released.
- `breach_type` is easy: a word-count baseline gets 91%.
- `setting_passes_audit`, `defense_for_technique`, `breach_data_location`, `advisory_names_fixed_version`, `detection_rule_technique` and `breach_type` have fewer than 230 test items each.
- US and vendor sources only.
- **Addresses.** E-mail addresses of people who report flaws or write code are replaced with [email] in every family (about 190 items). Names of ssh algorithms that look like addresses stay, because the hardening checks ask about them.

**Added on December 30, 2026, after the models had answered.** `setting_passes_audit`: 42 items with an observed value of 0 under a limit such as "15 minutes or less" are gone. A 0 often means that the limit is switched off, and the check does not say.

**Names after a title, December 30, 2026.** The shared name check did not see a surname after a title ("Dr. Miller") or a name written surname first ("Smith, Mary J"). A second check, `private.titled`, now leaves such records out of the kinds where a name would stand beside a verdict, a complaint, an accident or a funding decision: `breach_type` (5) and `breach_data_location` (13). It works by pattern, so a rare form can still slip through.
