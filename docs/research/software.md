# Software engineering: research, sources and reading log

Sector `software`, NAICS 5112, 5415 and 518. Written on 30 December 2026. The families are in [`instinctbench/sectors/software.py`](../../instinctbench/sectors/software.py). Vulnerabilities, weakness classes, attack techniques and phishing belong to the cybersecurity sector and are left out here.

## 1. Existing benchmarks

How to read the "seen" column. **Abstract**: the paper's abstract page was opened and the figures come from it. **Search**: only a search result or the earlier research notes were seen, no page was opened. No dataset was downloaded, so no label was checked by hand. "Not found" means that the pages seen do not say.

### Benchmarks for decision models in software

The first two are the nearest rivals. **Page** in the last column means that the dataset card or the project's own documents were read; no dataset was downloaded.

| Benchmark | Size | What it asks | Who made the answers | Licence | Weakness for our purpose | Seen |
|---|---|---|---|---|---|---|
| [SWE-Decide](https://swe-decide.dev/methodology) v0.7.0 (2026) | 1,000 items: [250 public](https://huggingface.co/datasets/jpoehnelt/swe-decide), 750 private; 33 models on its list | Seven stages, from intake to operations: change review, bisecting, test selection, migrations, rollouts, safety of scripts. 48 private items leave out a needed file | Running the code or the database, rules in code, fix commits. "Zero LLM judges". 157 items were checked blind, 91.7% agreement in the last round | Data CC BY 4.0, program Apache 2.0 | Small: 688 of the 750 private items are yes or no. Few items for each decision, so no threshold for one decision. No later outcome such as a revert or a merge was seen among its labels. Another [card](https://huggingface.co/datasets/benchcut/swe-decide) of the same name speaks of version 1.0 with 720 public items; which one is current is not clear to us | Page |
| [SWE-DecisionBench](https://huggingface.co/datasets/aiXcoder/SWE-DecisionBench-261105) 261105 (2026) | 4,000 questions, 20 tasks: 2,845 yes or no, 888 choice, 267 score | What code does, whether a rule applies, whether evidence supports a claim, which output to keep, which tool or effort to choose | Not stated in the card or in the [technical summary](https://github.com/aixcoder-plugin/aiXdecision-4b/blob/main/TECHNICAL_SUMMARY.md) | Apache 2.0; the material comes from two sets of agent runs under CC BY 4.0 | The origin of the labels is not given, and some questions ask for an opinion ("How much reasoning does `task` need?"). Made by the maker of the model that leads it | Page |
| [SWE-Decision](https://huggingface.co/datasets/uchicagobooth/SWE-Decision) (2026) | 17,264,163 rows, 174,056 of them test | Will this program pass this test? Which model should get this question? | Test results and recorded scores. Rows that no model of a group could judge were left out | Apache 2.0, with notices of the sources | Two decisions only. The choice of rows favours the models that chose them | Page |

### Other benchmarks on decisions close to ours

| Benchmark | Size | What it asks | Who made the answers | Licence | Weakness for our purpose | Seen |
|---|---|---|---|---|---|---|
| [ReDef](https://arxiv.org/abs/2509.09192) (2025) | 3,164 defective and 10,268 clean changes, 22 C and C++ projects | Will this change bring in a defect? | Revert commits; doubtful cases filtered by GPT votes and audits | Paper CC BY 4.0; data not found | A model helped to choose the items. One language family | Abstract |
| [CodeFlowLM](https://arxiv.org/abs/2512.00231) (2025) | Not found | Same, over time; also which line | JIT-Defects4J; the authors suspect wrong labels in it | Paper CC BY-NC-ND 4.0 | A method more than a benchmark | Abstract |
| [SWR-Bench](https://arxiv.org/abs/2509.01494) (2025) | 1,000 pull requests | Write a review | Issues in checked pull requests; a model decides whether a review covers them | Paper CC BY 4.0; data not found | Graded by a model | Abstract |
| [CR-Bench](https://arxiv.org/abs/2603.11078) (2026) | 584 tasks, 174 of them checked by hand (from a search result) | Find the defect in a pull request | Made from SWE-bench; a model grades the comments (from a search result) | Paper CC BY 4.0; data not found | Graded by a model | Abstract |
| [SWE-PRBench](https://arxiv.org/abs/2603.26130) (2026) | 350 pull requests | Find what human reviewers flagged | Review comments of people; a model judges matches (kappa 0.75) | Paper CC BY 4.0; data not found | The eight models find 15% to 31% of the flagged issues. Graded by a model | Abstract |
| [AACR-Bench](https://arxiv.org/abs/2601.19494) (2026) | Not found | Find defects with the whole repository at hand | "AI-assisted, expert-verified" | Paper CC BY 4.0; data not found | A model proposed the answers | Abstract |
| [MCR-Bench](https://arxiv.org/abs/2608.27442) (2026) | 2,269 tasks, five languages | Follow defects over several review rounds | Annotated; by whom not found | Not found | Same | Abstract |
| [FineCR](https://arxiv.org/abs/2612.01019) (2026) | 500 review comments, 240 pull requests, 10 Python projects | Raise the reviewer's point; then resolve it | Checked by hand, 14 criteria; a model judges | Not found | Small. Graded by a model | Abstract |
| [CRJudgeBench](https://arxiv.org/abs/2609.37216) (2026) | 1,199 review comments | Is this review comment technically right? | Real comments, and altered ones checked by experts | Paper CC BY 4.0; data not found | The nearest to a yes or no decision; small | Abstract |
| [Issue classification with language models](https://arxiv.org/abs/2506.00128) (2025) | NLBSE 2023 and 2024 competition data | Bug, feature or question (our knowledge of the competition, not in the abstract) | Not found | Paper CC BY 4.0; data not found | Three classes | Abstract |
| [Flaky tests from test code](https://arxiv.org/abs/2602.05465) (2026) | Two earlier datasets; [FlakeBench](https://www.cs.cornell.edu/~saikatd/papers/flakylens-oopsla25.pdf): 280 flaky and 8,294 other tests (from a search result) | Is this test flaky? | Not found | Not found | The authors find that test code alone often does not settle it. Ours shows the change to the test instead | Abstract |
| [Log level suggestion](https://arxiv.org/abs/2410.08499) (2024) | 9 Java systems | Which log level? | The projects' own code | Not found | One language, one question | Abstract |
| [MultiLogBench](https://arxiv.org/abs/2604.17529) (2026) | 63,965 code cases and 744 history cases, six languages | Where to log, at which level, with what text | The projects' own code | Paper CC BY 4.0; data not found | One area only | Abstract |
| [SQLEquiQuest](https://arxiv.org/abs/2412.05561) (2024) | Not found | Are two SQL queries equal on every database? | Not found | Paper CC BY 4.0; data not found | Models lean towards "equal". Equality on all data cannot be computed in general; ours asks about the data shown | Abstract |
| [LiCoEval](https://arxiv.org/abs/2408.02487) (2024) | Not found | Does a model name the licence of code it reproduces? | Licences of the original projects | Paper CC BY-NC-SA 4.0 | Tests the output of a model, not a compliance decision | Abstract |
| [Licences in the LLMware ecosystem](https://arxiv.org/abs/2602.10758) (2026) | 12,180 projects, 3,988 models, 708 datasets | Do the licences along a supply chain conflict? | 60 conflicts reported, 11 confirmed by developers | Paper CC BY 4.0; data not found | A study with a tool | Abstract |
| [AmPermBench](https://arxiv.org/abs/2604.04978) (2026) | 128 prompts, 253 actions that change something | Should the permission gate of a coding agent stop this action? | "Oracle ground truth" by the authors | Paper CC BY-NC-SA 4.0 | Small, and written for one product. The nearest benchmark to the decision that agents take at each step | Abstract |
| [UnderSpecBench](https://arxiv.org/abs/2607.02294) (2026) | 69 task families, 2,208 prompts | Does an agent stay inside the limits of a vague instruction? | Checks of the side effects | Not found | Needs an agent with tools | Abstract |
| [CRUXEval](https://arxiv.org/abs/2401.03065) (2024) | 800 Python functions of 3 to 13 lines | What does the function return? | Running the code | Not found | Old and widely used, so it may be in training data | Abstract |
| [CodeMMLU](https://arxiv.org/abs/2410.01999) (2024) | Nearly 20,000 questions | Code knowledge, repair, execution | Not found | Not found | Exam questions, not decisions at work | Abstract |

Not found: a benchmark that asks a language model whether a commit will be reverted, whether a fix belongs on a stable branch, which reviewer rule decides, or what a cron line, a version requirement, a set of git commands or a firewall list leads to. One search was made for the first and one for shell and git commands; the others were not searched for one by one. SWE-Decide has related questions on bisecting, migrations and rollouts; its private items cannot be compared with ours.

### Benchmarks that ask for work, not for a decision

| Group | Examples | Note | Seen |
|---|---|---|---|
| Fix an issue in a repository | SWE-bench Verified, [SWE-Bench Pro](https://arxiv.org/html/2509.16941v2) (1,865 tasks), [SWE-bench-Live](https://arxiv.org/abs/2505.23419) (1,319 at first release), [SWE-Lancer](https://arxiv.org/abs/2502.12115) (about 1,400 jobs) | Graded by tests. The first model on the list of Vals.ai reached 97.0% on SWE-bench Verified (1 September 2026) | Search |
| Work in a terminal or with git | [Terminal-Bench 2.0](https://arxiv.org/abs/2601.11868) (89 tasks), [GitGoodBench](https://arxiv.org/abs/2505.22583) (900 samples) | Graded by the state at the end | Abstract |
| Run operations | [AIOpsLab](https://arxiv.org/html/2501.06706v1) (48 problems), ITBench (94 scenarios), IaC-Eval (458) | Agents in a simulated system | Search |
| Write a function or program | [LiveCodeBench](https://arxiv.org/abs/2403.07974), [BigCodeBench](https://arxiv.org/abs/2406.15877) (1,140), EvalPlus, [SciCode](https://arxiv.org/abs/2407.13168) | Graded by tests | Search |
| Write or repair SQL | [Spider 2.0](https://arxiv.org/abs/2411.07763) (632), [BIRD-Critic](https://arxiv.org/abs/2506.18951) (530 and 570), [BIRD-Interact](https://arxiv.org/abs/2510.05318) (600) | Graded by running the query | Search |

**What is missing in the field.** Most software benchmarks ask for a patch or a program. The ones on review and triage are small, or a model grades or chooses part of the answers. SWE-Decide comes nearest to our aim: many small decisions side by side, with answers from running code and from rules, and no model as judge. It has 1,000 items in all. What we add is depth for each decision (thousands of items, enough to set and test a threshold), outcomes that the project recorded later, shares of the answers in the source, and dates. It has what we lack: pairs of the same code with and without the bug that are scored together, tests with reworded questions, a private part, and a blind check of 157 items by hand (its page does not say by whom).


## 2. Real decisions, and the family that stands for each

"Items" counts what is built. The last column compares the best cheap method (a word model or word overlap) with always giving the commonest answer. A large gap means that surface words carry much of the answer.

**Taken by coding agents at almost every step:** which command or call does the job, whether a command does what was asked, what a series of commands leaves behind, which file to open, which test to run, what a function or program does, whether a diff matches its description, and which version of a patch is the good one.


### Code review and change risk

| Decision in the workflow | Who takes it | Family | Label from | Demand | Items | Best cheap method / commonest answer |
|---|---|---|---|---|---|---|
| Decide which changes need a second look before they are merged | Reviewer, release engineer, merge bot | `commit_later_reverted` | later record | forecast | 16,000 | 0.62 / 0.52 |
| Decide how much testing a change needs | Reviewer, test lead | `commit_introduced_bug` | later record | forecast | 16,000 | 0.66 / 0.52 |
| Sort changes for the changelog and the next version number | Developer, coding agent | `commit_change_type` | publisher field | classify | 16,000 | 0.72 / 0.28 |
| Pick the fixes that go into a maintenance release | Maintainer of a stable branch | `fix_belongs_on_stable` | publisher field | classify | 16,000 | 0.75 / 0.52 |
| Check a commit before approving it | Reviewer, coding agent checking its own work | `diff_matches_message` | injected error | verify | 12,000 | 0.51 / 0.51 |
| Choose between two candidate patches | Developer, agent choosing between patches | `which_version_is_fixed` | later record | verify | 2,188 | 0.54 / 0.52 |
| Tell whether a fix is in the version a customer runs | Support engineer | `real_bug_still_in_code` (real errors) | later record | verify | 4,000 | 0.51 / 0.51 |
| Decide which pull requests to review first | Maintainer, review queue | `pull_request_merged` | later record | forecast | 8,558 | 0.60 / 0.54 |
| Ask the right people for a review | Merge bot, developer | `team_that_must_review` | arithmetic | compute | 3,892 | 0.23 / 0.23 |
| Proofread documentation and messages | Technical writer, reviewer | `real_typo_in_text` (real errors) | later record | read | 552 | 0.50 / 0.50 |

### Bugs and issue triage

| Decision in the workflow | Who takes it | Family | Label from | Demand | Items | Best cheap method / commonest answer |
|---|---|---|---|---|---|---|
| Find the change that broke something | Developer who bisects | `commit_that_caused_bug` | publisher field | match | 16,000 | 0.40 / 0.18 |
| Sort new issues | Triage team, support bot | `issue_type` | publisher field | classify | 10,135 | 0.83 / 0.32 |
| Route an issue to the team that owns it | Triage team, support bot | `issue_team` | publisher field | classify | 5,356 | 0.70 / 0.12 |
| File an issue under the right part of the product | Triage team, support bot | `issue_component` | publisher field | match | 17,242 | 0.50 / 0.19 |
| Decide what to work on first | Product or triage lead | `issue_priority` | publisher field | classify | 2,456 | 0.50 / 0.43 |
| Decide which reports to look into first | Triage team | `issue_outcome` | later record | forecast | 9,276 | 0.62 / 0.41 |
| Find where a reported bug sits | Developer, coding agent | `faulty_file` | later record | match | 3,518 | 0.33 / 0.21 |

### Code behaviour

| Decision in the workflow | Who takes it | Family | Label from | Demand | Items | Best cheap method / commonest answer |
|---|---|---|---|---|---|---|
| Find the function that does what is needed | Developer, agent that searches code | `function_description` | publisher field | match | 16,000 | 0.53 / 0.18 |
| Review a generated or edited function | Reviewer | `function_was_altered` | injected error | verify | 16,000 | 0.51 / 0.51 |
| Choose the error a caller can handle | Developer, coding agent | `exception_to_raise` | publisher field | classify | 4,338 | 0.68 / 0.43 |
| Choose what wakes somebody up | Developer, site reliability engineer | `log_level` | publisher field | classify | 16,000 | 0.55 / 0.30 |
| Predict what a piece of code does before running it | Developer, coding agent | `program_output` | arithmetic | compute | 9,000 | 0.20 / 0.20 |

### Tests and continuous integration

| Decision in the workflow | Who takes it | Family | Label from | Demand | Items | Best cheap method / commonest answer |
|---|---|---|---|---|---|---|
| Pick the tests to run or extend for a change | Developer, coding agent | `test_file_for_change` | publisher field | match | 15,239 | 0.45 / 0.19 |
| Tell a flaky test from a broken one | Build engineer | `flaky_test_or_not` | publisher field | classify | 2,826 | 0.73 / 0.51 |
| Predict which checks a push will start | Build engineer | `workflow_starts` | arithmetic | compute | 8,000 | 0.62 / 0.51 |
| Tell whether the tests are good enough to rely on | Test engineer, reviewer | `tests_catch_the_bug` | arithmetic | compute | 8,000 | 0.74 / 0.50 |

### Data and SQL

| Decision in the workflow | Who takes it | Family | Label from | Demand | Items | Best cheap method / commonest answer |
|---|---|---|---|---|---|---|
| Check a query before trusting its number | Data engineer, analyst | `sql_query_result` | arithmetic | compute | 9,000 | 0.20 / 0.20 |
| Accept a rewritten query | Data engineer, reviewer of generated SQL | `sql_queries_agree` | arithmetic | compute | 8,000 | 0.78 / 0.53 |
| Order the steps of a deploy | Backend developer, database administrator | `migration_before_or_after_deploy` | publisher field | classify | 11,714 | 0.91 / 0.52 |

### Packages, licences and releases

| Decision in the workflow | Who takes it | Family | Label from | Demand | Items | Best cheap method / commonest answer |
|---|---|---|---|---|---|---|
| Record the licence of a file in a dependency | Open-source compliance officer | `licence_of_notice` | publisher field | match | 4,877 | 0.36 / 0.20 |
| Decide whether a dependency may be used in a product | Open-source compliance officer, developer | `licence_category` | publisher field | classify | 2,544 | 0.74 / 0.30 |
| Decide whether a dependency may be added | Open-source compliance officer | `licences_fit_together` | publisher field | classify | 6,492 | 0.90 / 0.52 |
| Choose the version number of a release | Release engineer | `next_version_number` | publisher field | classify | 15,043 | 0.87 / 0.52 |
| Tell a user which version they need | Support engineer | `release_that_has_the_change` | injected error | read | 6,318 | 0.21 / 0.21 |
| Predict what a dependency update pulls in | Developer, build engineer | `version_installed` | arithmetic | compute | 8,000 | 0.23 / 0.23 |
| Find the systems that no longer get security updates | IT operations | `system_past_support` | arithmetic | compute | 8,000 | 0.20 / 0.20 |

### Configuration and operations

| Decision in the workflow | Who takes it | Family | Label from | Demand | Items | Best cheap method / commonest answer |
|---|---|---|---|---|---|---|
| Find the component behind a line in the log | Site reliability or support engineer | `log_line_source` | publisher field | match | 16,000 | 0.39 / 0.17 |
| Decide whether a command is safe to run | Operator, permission gate of an agent | `file_survives_commands` | arithmetic | compute | 8,000 | 0.54 / 0.54 |
| Tell whether a fix is in the release branch | Developer, coding agent | `change_is_on_branch` | arithmetic | compute | 8,000 | 0.67 / 0.51 |
| Pick the command to run | Operator, coding agent | `command_for_task` | publisher field | match | 20,000 | 0.45 / 0.21 |
| Approve or stop a command that an agent wants to run | Operator, permission gate of an agent | `command_does_what_is_asked` | injected error | verify | 16,000 | 0.50 / 0.50 |
| Pick the tool or call that does the job | Cloud engineer, tool-using agent | `api_operation_for_task` | publisher field | match | 10,765 | 0.45 / 0.18 |
| Return the right status, and decide whether to try again | Backend developer | `api_error_status` | publisher field | classify | 2,636 | 0.88 / 0.38 |
| Check a schedule before it goes live | Operator | `cron_next_run` | arithmetic | compute | 6,000 | 0.19 / 0.19 |
| Approve the time of a change | Change manager | `change_inside_window` | arithmetic | compute | 6,000 | 0.59 / 0.54 |
| Find out why a connection fails | Network engineer | `firewall_lets_through` | arithmetic | compute | 6,000 | 0.61 / 0.50 |

### Important decisions not covered, and why

| Decision | Why not |
|---|---|
| Is this review comment right? Was it acted on? | Comments sit on each pull request's own page. Collecting enough of them without an account would take days at the public rate limit, and they often name people. |
| Is this new issue a duplicate, and of which one? | The label exists, but the link to the other issue is in later comments, which were not collected. `issue_outcome` covers only "closed as a duplicate". |
| How severe is this bug, from 1 to 4, across many projects? | Mozilla's and Apache's trackers do not allow programs like ours to read them. `issue_priority` covers one project, Flutter. |
| Did this deploy cause the incident? Roll back or fix forward? | Public post-mortems are prose under unclear licences, and no field states the answer. |
| Is this alert worth waking someone? | No public record of alerts with their outcome under a licence that allows reuse was found. |
| Does this dependency update break the build? | The outcome is in continuous integration logs, which are deleted after some months. |
| Does this change need a design review, or tests? | Not written down as a field anywhere we looked. |
| Which answer solved the question? | Stack Exchange marks the accepted answer, but its content is CC BY-SA. The guide allows that only as a last resort, so it is left for the maintainers to decide. |
| Vulnerable dependency, secret in code, unsafe code | Belongs to the cybersecurity sector. |
| How long will this take? | Story points are kept in private trackers. |

### The decisions of the sector map, and where they are

[`sector-map.md`](sector-map.md) names eleven decisions for this sector.

| Decision in the map | Here |
|---|---|
| Will a pull request be merged? | `pull_request_merged` |
| Will a change be reverted? | `commit_later_reverted` |
| Severity of a bug | `issue_priority`, for Flutter only |
| Route a bug to the right component | `issue_component`, `issue_team` |
| Duplicate, invalid or real | `issue_outcome` |
| What does a function return? | `program_output` |
| Does a patch pass the tests? | `tests_catch_the_bug`, with programs of our own |
| Does an update break compatibility? | `next_version_number` |
| Does a dependency have a known flaw? | Left to the cybersecurity sector |
| Which answer solved a question? | Not covered, see above |
| Does a licence allow a use? | `licences_fit_together`, `licence_category` |


## 3. Sources

All records were read on 30 December 2026 without an account or a key. The histories are read with `git` from partial clones that were deleted afterwards. Nothing that was downloaded was run. Author names, handles and addresses are removed before a row is stored. The commit, the project and its licence stand in the `evidence` of each item.


| Source | Publisher | Address | Licence | Rows kept | Size | What gives the label |
|---|---|---|---|---|---|---|
| `git-history-bsd` | PyTorch, Go, Flutter, FreeBSD and DPDK projects | <https://github.com/pytorch/pytorch> | BSD-2-Clause and BSD-3-Clause, stated per item | 96,806 | 19.1 MB | Revert links, `Fixes:` and stable trailers in later or the same commits |
| `git-history-mit` | Angular, Visual Studio Code and Mesa projects | <https://github.com/angular/angular> | MIT | 88,047 | 15.1 MB | Revert links, `Fixes:` trailers, Conventional Commits prefix |
| `git-history-apache` | LLVM, Open vSwitch, OVN, TensorFlow and Zephyr projects | <https://github.com/llvm/llvm-project> | Apache-2.0 (LLVM: Apache-2.0 WITH LLVM-exception), stated per item | 42,811 | 9.2 MB | Revert links, `Fixes:` trailers |
| `git-diffs-bsd` | Django, pandas, scikit-learn, Go, Celery, SymPy and NumPy projects | <https://github.com/django/django> | BSD-3-Clause | 46,819 | 15.6 MB | The patch itself: before, after, message |
| `git-diffs-mit` | Angular, Rails, Laravel, Vite, Vue, Babel, webpack and Pydantic projects | <https://github.com/angular/angular> | MIT | 39,530 | 12.0 MB | The patch itself: before, after, message |
| `git-diffs-apache` | Apache Kafka, Airflow, Flink, Spark, Home Assistant, etcd and Prometheus projects | <https://github.com/apache/kafka> | Apache-2.0 | 38,648 | 12.2 MB | The patch itself: before, after, message |
| `git-diffs-tests` | Apache Pulsar, Cassandra and Ozone, Kubernetes, Ray and Next.js projects | <https://github.com/apache/pulsar> | Apache-2.0 and MIT, stated per item | 3,922 | 1.5 MB | The author's message on commits that touch only tests |
| `python-functions-bsd` | Django, pandas, scikit-learn, NumPy, SciPy, SymPy, NetworkX, Celery, Flask and PyTorch projects | <https://github.com/django/django> | BSD-3-Clause | 24,187 | 3.7 MB | First paragraph of the docstring; exception class raised |
| `python-functions-mit` | SQLAlchemy, Twisted, pip, setuptools, Pydantic, FastAPI, LangChain, pytest and Poetry projects | <https://github.com/sqlalchemy/sqlalchemy> | MIT | 19,253 | 2.7 MB | First paragraph of the docstring; exception class raised |
| `python-functions-apache` | Airflow, Transformers, JAX, Home Assistant, OpenStack Nova and Neutron, Salt, xarray, Tornado and Beam projects | <https://github.com/apache/airflow> | Apache-2.0 | 33,216 | 5.7 MB | First paragraph of the docstring; exception class raised |
| `java-log-statements` | Apache Hadoop, HBase, Kafka, Flink, Cassandra, ZooKeeper, Hive, Pulsar, NiFi, Camel, Druid and Iceberg projects | <https://github.com/apache/hadoop> | Apache-2.0 | 28,599 | 5.0 MB | Level and class of the log call |
| `gitlab-migrations` | GitLab (Community Edition, mirror kept by GitLab) | <https://github.com/gitlabhq/gitlabhq> | MIT Expat (files outside ee/, jh/ and doc/) | 12,382 | 1.3 MB | Folder `db/migrate` or `db/post_migrate` |
| `tldr-pages` | tldr-pages contributors | <https://github.com/tldr-pages/tldr> | CC BY 4.0 | 34,082 | 1.2 MB | The command under each task |
| `scancode-licence-rules` | AboutCode (ScanCode LicenseDB) | <https://github.com/aboutcode-org/scancode-toolkit> | CC BY 4.0 | 39,245 | 3.5 MB | `license_expression` and `category` |
| `osadl-licence-checklists` | Open Source Automation Development Lab (OSADL) eG | <https://www.osadl.org/OSADL-Open-Source-License-Checklists.oss-compliance-lists.0.html> | CC BY 4.0 | 14,400 | 0.1 MB | Yes or No in the compatibility matrix |
| `endoflife-date` | endoflife.date contributors | <https://endoflife.date/> | MIT | 9,635 | 0.1 MB | `eol` date of each release cycle |
| `aws-api-models` | Amazon Web Services (botocore service models) | <https://github.com/boto/botocore> | Apache-2.0 | 27,680 | 1.7 MB | Operation name; HTTP status of each error |
| `github-issues-bsd` | Flutter, PyTorch and Go projects | <https://github.com/flutter/flutter/issues> | BSD-3-Clause (content added to a repository is under the repository's licence, GitHub terms D.6) | 27,487 | 9.7 MB | Labels, closing reason |
| `github-issues-mit` | Visual Studio Code and Rust projects | <https://github.com/microsoft/vscode/issues> | MIT (content added to a repository is under the repository's licence, GitHub terms D.6) | 16,838 | 4.6 MB | Labels, closing reason |
| `github-issues-apache` | Kubernetes and LLVM projects | <https://github.com/kubernetes/kubernetes/issues> | Apache-2.0 (LLVM: Apache-2.0 WITH LLVM-exception; issues are contributions under section 1 of the licence) | 19,459 | 7.9 MB | Labels, closing reason |
| `github-pull-requests` | Visual Studio Code, Flutter, Kubernetes, LLVM, Rust and Home Assistant projects | <https://github.com/flutter/flutter/pulls> | MIT, BSD-3-Clause or Apache-2.0, stated per item (content added to a repository is under the repository's licence, GitHub terms D.6) | 12,000 | 2.4 MB | The mark that GitHub sets on a merged pull request |
| `project-changelogs` | About 130 open-source projects, named per item | <https://github.com/angular/angular/blob/main/CHANGELOG.md> | MIT, Apache-2.0, BSD or ISC, read from each project's licence file and stated per item | 21,699 | 3.4 MB | Version number of each release; lines under it |
| `code-owner-files` | Open-source projects with a CODEOWNERS file, named per item | <https://github.com/DataDog/datadog-agent/blob/main/.github/CODEOWNERS> | MIT, Apache-2.0 or BSD, read from each project's licence file and stated per item | 15 | 1.0 MB | The ordered rules |
| `iana-port-registry` | Internet Assigned Numbers Authority (IANA) | <https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml> | CC0 1.0 | 11,461 | 0.1 MB | Service and port (names used in firewall rules) |
| `iana-time-zone-database` | Internet Assigned Numbers Authority (IANA) | <https://www.iana.org/time-zones> | Public domain | 312 | 0.0 MB | Zone names (rules are computed with the same data) |
| `instinctbench-programs` | InstinctBench (programs written and run by the code in this file) | <https://github.com/naturalintell/instinctbench> | Apache-2.0 | 50,327 | 2.6 MB | What our own programs, tests and commands did when they ran |

**Licence of issues.** GitHub's terms of 27 April 2026, section D.6, say that content which a user adds to a repository with a licence notice is offered under the same terms. Section 1 of the Apache License 2.0 also counts messages on issue trackers as contributions. We rely on both. This is our reading, not legal advice.

### Sources that were rejected or not used

| Source | Reason |
|---|---|
| Linux kernel history | GPL. The task allows its metadata only; the other histories give enough, so nothing of Linux is used |
| Bugzilla of Mozilla | `robots.txt` disallows everything except a few pages, and `/rest` is not among them. The sector map marks this address as open; it was checked again on 30 December 2026 |
| Jira of the Apache Software Foundation | `robots.txt` disallows programs that are not on its list |
| deps.dev interface | `robots.txt` disallows everything |
| Archives on gitlab.com | `robots.txt` disallows them. GitLab's own mirror on GitHub is used instead |
| APIs.guru directory of interface descriptions | Holds descriptions "acquired under fair use": the licence of each is unclear |
| Stack Exchange dump | CC BY-SA, see the decisions not covered |
| GH Archive | Mixed content: many repositories without a licence. The merge mark and the reverts that the map wants from it come from GitHub's public search and from the histories themselves |
| IDoFT list of flaky tests, FlakeBench | Academic datasets; their terms and the way they were labelled were not checked. We went to the commits instead |
| Loghub logs | Terms not checked; `java-log-statements` does the job |
| Metadata of npm, PyPI and crates.io | Terms of reuse not checked |
| GitLab documentation | CC BY-SA. Only the migrations (MIT Expat) are used |
| Folders under other licences inside permissive projects | For example FreeBSD's `contrib` and `sys/gnu`, or the kernel datapath of Open vSwitch: left out by path |
| OSV, NVD, the list of exploited vulnerabilities of CISA, ATT&CK, EPSS and the breach reports | Named in the sector map for software and cybersecurity. They belong to the cybersecurity sector; no family here uses one |


## 4. Reading log

An AI system (Claude) did this reading, not a person. For each family it read at least ten test items, wrote its answers down before it saw the key, and then compared. No key was ever changed: where something was wrong, the rule that makes the items was changed, or the family was dropped. The families were rebuilt after such a change. Where a family was read more than once, the later readings show some of the same items again.

Disagreement does not mean that a key is wrong. Whether a change is reverted later, or which priority a team gives, cannot be worked out with certainty from the text. Such families measure how much of the outcome can be foreseen.


| Family | Read | Agreed with the key | What was found, and what changed |
|---|---|---|---|
| `commit_later_reverted` | 10 | 6 of 10 | The outcome is not in the text, as expected. A reviewer's name stood in one message: the privacy rules were widened and the histories fetched again. The project `core` is now shown as `home-assistant`. |
| `commit_introduced_bug` | 10 | 7 of 10 | The outcome is not in the text, as expected. |
| `commit_change_type` | 10 | 9 of 10 | One commit that adds pages of a guide to the build carries the type `build`; it was read as documentation. |
| `fix_belongs_on_stable` | 10 | 9 of 10 | One DPDK fix reads like a fix for the stable branches, but its author did not mark it. |
| `diff_matches_message` | 20 | 10 of 10, 10 of 10 | A later search of all items found commits to lists of people (code owners, maintainers, authors). Such commits are now left out of every family that reads diffs, and these ten were read after that. |
| `which_version_is_fixed` | 20 | 9 of 10, 7 of 10 | First reading: one "fix" only changed a description, so fixes to wording were left out. Second reading, ten other items: one more pair differed only in a web address inside a description; pairs without a change to code are now left out as well. The three misses were in Celery, SymPy and Airflow, where both versions look reasonable without the bug report. |
| `real_bug_still_in_code` | 10 | 9 of 10 | One item from pydantic: the note does not say what was wrong, so the few lines shown do not settle it. |
| `pull_request_merged` | 10 | 7 of 10 | All three misses were judged as merged and were closed: two small LLVM changes that read well, and one in VS Code. The outcome depends on reviewers and on overlapping work, which the text does not show. Manual updates of a dependency, and lines that come from a project's form, were seen and are now left out. |
| `commit_that_caused_bug` | 10 | 8 of 10 | Two DPDK fixes: other earlier commits of the same driver fitted the text as well as the one that the fix names. |
| `issue_type` | 20 | 8 of 10, 10 of 10 | First reading (eight of ten): two Rust issues that read like bugs carry the labels for an enhancement and for a discussion. When the Kubernetes issues were added, one text still held the command `/kind failing-test`, which names the label. Such commands are now removed from every report, and these ten were read after that. One ticket opened by a program ("flaked 20 times in the past week") was found and that kind is left out. |
| `issue_team` | 10 | 9 of 10 | Kubernetes gave the storage group an issue on empty directories that a restarted node agent unmounts; the node group would fit as well. |
| `issue_component` | 20 | 10 of 10, 9 of 10 | First reading: Rust's tracking issues for release notes, opened from a template by a program, are now left out. Second reading: the miss is between two parts of LLVM's Fortran compiler, and the plain label `flang` was offered beside its parts. Such umbrella labels are now left out. |
| `issue_priority` | 10 | 4 of 10 | Priority is a judgement of the team: all six misses are one step away from the key. Tickets that a program opens and rates by itself ("... is 14% flaky") were found on the first look and are left out, here and in the other tracker families. |
| `issue_outcome` | 20 | 6 of 10, 8 of 10 | The outcome is not in the text, as expected. In VS Code one crash report was closed because it could not be reproduced, and one report on terminals was a duplicate. A colon left over from a removed title tag, and tickets that ask for a backport to an older Go release, were found and removed. |
| `faulty_file` | 20 | 9 of 10, 8 of 10 | The misses: two files on assets in Flutter, and an LLVM crash whose title names one compiler pass while the fix is in another. In the first reading one issue stood twice, because two commits close it. There is now one item for each issue, and a file that any of its commits changed is never a wrong option. |
| `function_description` | 10 | 10 of 10 | One wrong option was only an author credit. Such docstrings are now left out. |
| `function_was_altered` | 10 | 10 of 10 | Nothing to change. |
| `exception_to_raise` | 10 | 9 of 10 | One place in JAX rejects an "unsupported" shape with `ValueError`; it was read as `NotImplementedError`. |
| `log_level` | 10 | 8 of 10 | Two misses, both between debug and warn: Ozone logs a skipped step at debug, Hive logs a missing file that it ignores on purpose at warn. The level is the author's choice, and projects differ. |
| `log_line_source` | 10 | 10 of 10 | Nothing to change. |
| `test_file_for_change` | 30 | 10 of 10, 9 of 10, 10 of 10 | First reading: helpers such as `init.cpp` and `latest.ts` counted as test files, and some options had the same file name. Both rules were tightened. The second reading (nine of ten) missed between two test files of one folder in Go. The gate's second build then showed that some wrong options changed from run to run; the order is now fixed, and this is the reading after that. |
| `flaky_test_or_not` | 20 | 8 of 10, 7 of 10 | Two tests, in Laravel and Kafka, whose change looks like a cure for flakiness, but whose message only says "Fix". The key follows the author's words, so some "no" items are flaky tests whose author did not say so. |
| `workflow_starts` | 10 | 10 of 10 | Nothing to change. |
| `program_output` | 10 | 10 of 10 | Nothing to change. |
| `tests_catch_the_bug` | 20 | 10 of 10, 10 of 10 | After the first reading, the number of tests was found to give part of the answer away (a cheap method reached .81). The generator now keeps both answers equal for each function and kind of mistake. The second reading is of ten items made after that. |
| `file_survives_commands` | 10 | 10 of 10 | Nothing to change. |
| `change_is_on_branch` | 10 | 10 of 10 | Nothing to change. |
| `sql_query_result` | 10 | 10 of 10 | Nothing to change. |
| `sql_queries_agree` | 10 | 10 of 10 | Nothing to change. |
| `migration_before_or_after_deploy` | 10 | 9 of 10 | One migration that empties a table runs before the deploy; it was read as one that runs after it. |
| `licence_of_notice` | 10 | 9 of 10 | One notice: the reviewers of ScanCode recorded LGPL 2.0 or later, another version was chosen. Copyright holders are now hidden. |
| `licence_category` | 20 | 8 of 10, 9 of 10 | First reading: both misses were texts filed under the collective name `other-copyleft`. Such names are now left out. Long licences were also cut before the clause that decides; they now show the passages on what may and must be done. Second reading: ScanCode files one source-available licence of Comodo as non-commercial; it was read as proprietary but free. |
| `licences_fit_together` | 10 | 10 of 10 | Nothing to change. |
| `next_version_number` | 60 | 10 of 10, 10 of 10, 10 of 10, 9 of 10, 7 of 10, 9 of 10 | First three readings: changelog headings and words such as "breaking" were already removed, and names of contributors that a later search found are gone. Then dates in words ("October 30, 2026") were added, the source was read again, and three times ten changed items were read. One Angular CLI entry held only scraps of an HTML table; such entries are left out. Both misses on Changesets showed a fault of ours: in "Thanks @a! - Fix the bug" the rule that removes thanks also removed the change. That is repaired (335 releases). The other misses are patch releases that read like minor ones, or the reverse. |
| `release_that_has_the_change` | 56 | 10 of 10, 10 of 10, 10 of 10, 10 of 10, 10 of 10, 6 of 6 | The first draft showed names of contributors. Linked profiles, thanks, lists of contributors, handles and names in brackets are now removed. After the source was read again for dates, 26 changed items were read in three rounds. Cut brackets such as "(Fixed" at the end of a line are removed, and a prefix of several words ("false positives:") now stays, because the change cannot be understood without it. |
| `version_installed` | 10 | 10 of 10 | Nothing to change. |
| `system_past_support` | 10 | 10 of 10 | Nothing to change. |
| `command_for_task` | 10 | 10 of 10 | Pages on attacks and password recovery were already left out. |
| `command_does_what_is_asked` | 10 | 10 of 10 | Nothing to change. |
| `api_operation_for_task` | 10 | 10 of 10 | Nothing to change. |
| `api_error_status` | 10 | 10 of 10 | Nothing to change. |
| `cron_next_run` | 10 | 10 of 10 | Cron programs differ on whether `*/10` in the day field counts as a limit. Such fields are no longer used. |
| `change_inside_window` | 10 | 10 of 10 | Nothing to change. |
| `firewall_lets_through` | 10 | 10 of 10 | Nothing to change. |
| `team_that_must_review` | 10 | 10 of 10 | Rules that name a person instead of a team were already left out. |
| `real_typo_in_text` | 20 | 9 of 10, 9 of 10 | Django changed "require that a view only accept" to "accepts"; many would call the first form correct. In an Angular guide the correction replaces a wrong class name that reads well. The key says what the project corrected, and some corrections are not typos in the strict sense. |

**Checks by program.** The simulators behind two families were compared with the real tools on scripts that our own generator wrote: 230 shell scripts with a real shell and 72 git scripts with real git. There was no difference.

**Found by the second build.** `test_file_for_change` gave other wrong options in a second run, because random draws followed the order of a set. The words are now sorted first, and three runs with different hash seeds give the same items.

**Names of people.** The first version of the gate looked for free mail addresses and social security numbers only. Our own search for handles, addresses, phone numbers and home folders led to the first rules: handles and addresses are hidden, and commits to lists of code owners and maintainers are left out. The shared check `instinctbench.private` then marked 426 items. A corrected version, which also knows the commonest first names, led to a change in 21 more items from commits, pull requests and issues. We read the marked places and sorted them.

- **Hidden now.** In the text of commits, pull requests and issues every name we can find becomes `[name]`: who reported, reviewed, wrote or broke something, signatures, and "X pointed out". This is wider than the shared check, whose list of names is American: phrases such as "thanks … for the report" also catch names that are not in it. Windows home folders with a space in them are shown as `C:\Users\user name`, because some reports are about that space. Lines that name a program as helper, such as `Assisted-by:`, stay. So do dates, products, chips and games that look like a name, such as "Thu Jun 4" in a version line.
- **Left out now.** Commits to team pages, lists of reviewers and lists of collaborators, as was already the case for owners and maintainers.
- **Effect.** 355 items have a changed text and 294 were replaced by another record of the same source. No label of a kept record changed.

The corrected check marks 376 items. They stay, for these reasons:

| What is named | Items | Where | Why it stays |
|---|---|---|---|
| Credits in public changelogs | 141 | `next_version_number` 66, `release_that_has_the_change` 38, `diff_matches_message` 33, `real_typo_in_text` 4 | The project thanks the person in its published release notes. Nobody is blamed |
| Owners, authors and contacts in licence texts | 84 | `licence_category` 68, `licence_of_notice` 16 | The licence asks that its notice stays whole |
| Products, methods, chips, games, places and firms | 55 | 14 families, most in `licence_category` 16 and `function_description` 14 | Not a person |
| Licences that are named after a person | 38 | options of `licence_of_notice` | It is the name of the licence |
| Dates and sentence ends | 25 | 10 families, most in `faulty_file` 7 | Not a person: a weekday before a month, or a word before and a word after a full stop |
| Made-up customers and well-known programmers in sample data | 17 | `command_for_task` 11, `diff_matches_message` 3, three others | Example values |
| Cited papers, manuals, authors in package files | 16 | `diff_matches_message` 14, `function_was_altered` 1, `which_version_is_fixed` 1 | Published work and its authors |

An older rule of ours still puts `[name]` in lines of the form "Copyright 2004 …" in the two licence families (about 480 items). The kind of licence does not depend on it.

**Checked against the newer guide.** The guide asks for dates, a family with "the record does not say", natural shares, five publishers and a long list of fixed options. `release_that_has_the_change` has the first kind: in about two of ten items code takes the deciding line out. `issue_team` has 22 fixed options. Natural shares are given for the five families in which a rule of ours thins out one answer. Dates: 71% of the releases in the changelogs had one, now 82%; the rest give none.

**Found while reading.** Some Kubernetes reports held commands to the project's bot, such as `/kind failing-test`, which name the label. They are removed from every report. Tickets that programs open are left out as well.

**Dropped.** `api_call_only_reads` (does this call only read, or does it change something?): a word model reached .98, because the verb at the start of the name gives the answer.

**Lines that the gate marks LOOK, and why they stay.**

| Family | Line | Reason |
|---|---|---|
| `which_version_is_fixed`, `flaky_test_or_not`, `team_that_must_review`, `issue_priority`, `faulty_file`, `licence_of_notice`, `licence_category`, `exception_to_raise`, `api_error_status` | Fewer than 5,000 items | The records hold no more that meet the rules. Adding weaker records would lower the quality of the key |
| `function_description`, `function_was_altered`, `exception_to_raise`, `log_level`, `log_line_source`, `licence_of_notice`, `licence_category`, `licences_fit_together`, `command_for_task`, `command_does_what_is_asked`, `api_operation_for_task`, `api_error_status` | No item has a date | The source is a snapshot. It does not say when a function, log line, rule or page was written, and we do not guess |
| `api_operation_for_task`, `command_does_what_is_asked`, `commit_later_reverted`, `commit_that_caused_bug`, `diff_matches_message`, `faulty_file`, `flaky_test_or_not`, `function_was_altered`, `issue_component`, `issue_outcome`, `issue_priority`, `issue_team`, `issue_type`, `licence_category`, `licence_of_notice`, `next_version_number`, `pull_request_merged`, `real_typo_in_text`, `release_that_has_the_change`, `test_file_for_change`, `which_version_is_fixed` | Items may name a person | Read and sorted in the table above |

Option length was also tested for every family whose options change from item to item. Picking the shortest or the longest option never scores more than 1.45 times chance.

**Added on December 30, 2026, after the models had answered.** `real_typo_in_text` counted changes of wording and of names in code as typing errors ("firstly" to "first"). It now keeps only fixes of a word that fewer than three of the projects use into one that three or more use, with at most two letters different: 552 items instead of 1,070.

## 5. Limits

- **Open source is not all software.** Most records come from large, active, public projects. Reverts, labels and commit messages in a company can look different.
- **An absent link is read as "no".** A change counts as not reverted, or as not the cause of a bug, when no later commit says so. Some of these "no" answers are bugs that nobody has found or linked.
- **Labels are the project's choice.** Types, areas, priorities, log levels and version numbers follow the habits of each project. A model that disagrees is not always wrong.
- **Trackers show closed issues only.** Open issues have no outcome yet. Labels were read on 30 December 2026 and may differ from the first label an issue got. "Completed" is GitHub's default closing reason, so some issues marked as fixed were closed for another reason.
- **Reports are cleaned by rule.** Links, names, home folders, network addresses and keys are replaced by a placeholder, which can take away a hint that a maintainer had.
- **Classes are balanced.** In the histories used, about 2% of commits are reverted within a year, about 10% are later named as the cause of a bug, about 16% are marked for a stable branch, and about 86% of the closed pull requests in the six projects are merged. In the licence matrix 72% of the yes and no answers are yes. The items show both answers equally often. A threshold from this benchmark has to be checked at the user's own rates.
- **Models have seen much of this.** The projects are famous, and most of their history is older than the models. Where the source has a date, the item carries it, so that newer items can be scored apart. For commits it is the day of the commit, also where a later commit settles the answer. The guide asks for the day of the record that settles the answer. A change that was never reverted has no such record, so the day of the revert would mark one answer only and fill the newest items with it. The day of the commit treats both answers alike, and an item that is newer than a model is then new in every part. `commit_introduced_bug` leaves out changes younger than 540 days, because a bug needs time to be found, so its newest item is from July 2025.
- **Some families are made by code**: programs, shell and git scripts, SQL, cron lines, windows, firewall lists and inventories. They test exact working, not judgement, and look cleaner than real files.
- **Diffs and texts are short.** Large changes, which are the hard part of review, are left out because the content must stay short.
- **Placeholders.** In a few hundred stored commit messages an earlier rule took a package version such as `vite@5.0.1` for an email address. They show `[address]` in its place.
- **Names.** In commits, pull requests and issues, handles, addresses and names of people are hidden by rule. Changelogs keep their credits, and licence texts keep their owners. A rule finds likely names, not all of them: a first name alone, or a name that is rare in the United States and stands outside the usual phrases, can remain.
- **Not legal advice.** OSADL calls its matrix work in progress and asks users to check its date. The categories are those of ScanCode's reviewers.

**Added on December 30, 2026, after the models had answered.** `real_typo_in_text`: two passages with a small letter in a proper name ("english") are left out.
