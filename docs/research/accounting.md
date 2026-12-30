# Accounting, audit and tax: research, sources and reading log

Sector `accounting`, NAICS 5412 (accounting, tax preparation, bookkeeping, payroll). Code: `instinctbench/sectors/accounting.py`. Written in December 2026 by an AI system, which also did the reading in section 4. No accountant has reviewed the items.

## 1. Existing benchmarks

"Read" means that I read an extract of the page or paper. "Search result" means that I saw only what a search engine or the project's earlier notes said about it. "Not found" means that the page I read did not say.

| Benchmark | What it asks | Size | Who made the labels | Licence | Weakness for our purpose | Seen as |
|---|---|---|---|---|---|---|
| [DualEntry Accounting AI Benchmark 2026](https://www.dualentry.com/accounting-ai-benchmark) | Tasks in one company's books: classification, journal entries, reconciliation, close | 101 tasks in 8 areas | The vendor, on a synthetic company | Not found | Small, made and run by a vendor that sells accounting software | Read |
| [Digits study 2026](https://digits.com/blog/frontier-models-now-beat-human-accountants/) | Put a bank transaction in the right ledger account | 2,000 transactions of 4 businesses; an earlier study had 17,792 from more than 100 | A panel of accountants | Data not released | Vendor study; cannot be repeated | Read |
| [AccountingBench](https://accounting.penrose.com/) (Penrose) | Close the books of one software business, month after month | One company | The books as closed by accountants | Not found | One company; one long task and no single decisions | Read |
| [TaxCalcBench](https://github.com/column-tax/tax-calc-bench) | Fill in a whole US tax return from its facts | 51 hand-made returns for 2024; a second version covers 2025 | Tax experts and a tax engine | MIT | Few returns, all invented; asks for a whole return | Read |
| [TaxBench](https://daplab.cs.columbia.edu/projects/taxbench/) (Columbia) | US returns with supporting documents | 55 scenarios for 2025 | Facts written by a language model, reviewed by CPAs | Not released when read | Not available; invented facts | Read |
| [SARA](https://nlp.jhu.edu/law/) (Johns Hopkins) | Apply nine sections of the US tax code to short cases | 376 cases | Its authors, by hand | Not found | Small; from 2020 | Search result; only its listing was read |
| [FinAuditing](https://arxiv.org/abs/2510.08886) | Find tag, relation and arithmetic faults in XBRL filings | 1,102 instances | Messages of an XBRL checker, parsed with a language model | CC BY 4.0 | About 33,000 tokens for each item; public companies only | Read |
| [FinVerBench](https://arxiv.org/html/2605.29586) | Say whether financial statements are consistent | 1,985 instances from 43 companies | Errors put in by code | Not found | Only 43 clean statements | Read |
| [AuditCopilot](https://arxiv.org/abs/2512.02726) | Find odd journal entries | One synthetic ledger and one private ledger | Rules and put-in anomalies | Not found | The real ledger is private | Read |
| [REIMBURSEBENCH](https://aclanthology.org/2026.findings-emnlp.821.pdf) | Audit expense claims against a policy | 151 workflows | Experts, by rubric | Not found | Synthetic policies; needs images | Read |
| [TaxPraBen](https://arxiv.org/html/2604.08948) | Chinese tax practice | Not noted | ChatGPT took part in building it | Not found | Chinese law; labels touched by a model | Read |
| TaxEval (Vals AI), PersonalTaxBench (Turing), FinTagging, FinLoRA, FinMaster, CPA and CA exam sets | Exam questions, XBRL tags, suites | Various | Various | Unverified | Exam sets are close to saturated; XBRL is covered by the finance part of this benchmark | Search result |
| [FinBalance](https://arxiv.org/abs/2606.15949) | Turn source documents into cited journal entries and a balance sheet, and find contradictions | 710 records | A deterministic generator with a ledger; scenarios written by people | CC BY 4.0 | Invented businesses; one long task for each record | Read (abstract) |
| [FinancialAuditBench](https://arxiv.org/abs/2609.32835) | Fill in and review audit workpapers | 90 tasks in six synthetic engagements | Audit experts, more than 1,100 hours | CC BY 4.0 (paper) | Synthetic; 179 files for each engagement; for agents | Read (abstract) |
| [Regulated and sensitive text](https://arxiv.org/abs/2612.22646) | Yes/no and class questions for small decision models, tax statutes among them | 27,740 items from 13 sets | Those of the 13 sets | CC BY 4.0 (paper) | The nearest in form to ours, but not about books, payments or audits | Read (abstract) |
| AccountingBench (Mercor), sgsystems invoices, TypeSafe EvalSafe | 100 tasks; not published yet; 6,874 invoice questions | | Rubrics with a model as judge; a rules engine; agreement of two language models | Not found | The first and the third have labels touched by a model | This project's two research reports; not opened by me |
| [AppSci-Bench](https://arxiv.org/pdf/2611.25360), [Automating Financial Statement Audits](https://arxiv.org/html/2506.17282v1), [arXiv 2509.13471](https://arxiv.org/pdf/2509.13471) | Not established | Not found | Not found | Not found | | Search result |

**What is missing.** We found no open set in which the answer comes from the books of a real organisation, with many payers and suppliers, and in which the questions are the single decisions that a clerk or an auditor takes all day. That is what this sector adds.

## 2. Real decisions, and the family that stands for each

| Step | Who decides | Family |
|---|---|---|
| Code an invoice line to an expense account | Accounts payable clerk | `payment_account_code` |
| Capitalise a purchase or expense it | Bookkeeper, controller | `capital_or_operating` |
| Pick the other side of a journal entry | Staff accountant (US federal) | `journal_entry_account` |
| Categorise a card purchase | Bookkeeper | `card_merchant_category` |
| Match an invoice to its order | Accounts payable clerk | `po_invoice_mismatch` |
| Stop a second payment of one invoice | Accounts payable clerk | `duplicate_payment` |
| Spot a purchase that was split to stay under a limit | Card programme reviewer, internal auditor | `split_purchase` |
| Find the invoices that a payment covers | Accounts receivable clerk | `payment_application` |
| Check the arithmetic of an invoice | Accounts payable clerk | `invoice_line_check` |
| See which invoices will be paid late | Accounts payable lead | `invoice_paid_late` |
| Write a finding in its five parts | Auditor | `audit_finding_part` |
| Read the amount to recover from a finding, or ask for it because it is not stated | Grant officer, audit reviewer | `questioned_cost_amount` |
| Match a recommendation to its finding | Auditor, audit reviewer | `audit_finding_recommendation` |
| Judge whether a finding will come back | Auditor, grant officer | `audit_finding_repeats` |
| Pick the programs that a single audit must test | Auditor of federal grants | `type_a_program_count` |
| Check the threshold and the low-risk claim on a filed form | Audit reviewer | `real_type_a_threshold`, `real_low_risk_claim` |
| Choose the yearly return of an exempt organisation | Tax preparer | `exempt_return_form` |
| Send a tax question to the right team | Tax adviser (UK) | `uk_tax_topic` |
| Find the Code section behind a client's question | Tax adviser (US) | `ruling_subject` |
| Work out income tax on wages | Tax preparer | `income_tax_on_wages` |
| Work out yearly depreciation | Tax preparer, bookkeeper | `depreciation_deduction` |
| Work out income tax to withhold | Payroll clerk | `federal_withholding` |
| Check Social Security and Medicare tax | Payroll clerk | `payroll_tax_check` |

### The families

The last two columns show what the best cheap method and the commonest answer get on test items. "New" counts the items dated July 2026 or later.

| Family | Area | Type | Label from | Demand | Items | Test | New | Cheap | Commonest |
|---|---|---|---|---|---|---|---|---|---|
| `payment_account_code` | Bookkeeping & ledgers | choice | publisher_field | match | 19,754 | 2,213 | 1,211 | 40% | 21% |
| `capital_or_operating` | Bookkeeping & ledgers | noul | publisher_field | classify | 5,364 | 589 | 365 | 87% | 68% |
| `journal_entry_account` | Bookkeeping & ledgers | choice | publisher_field | match | 3,379 | 384 |  | 58% | 22% |
| `po_invoice_mismatch` | Payables & receivables | choice | injected_error | verify | 13,704 | 1,360 |  | 27% | 20% |
| `duplicate_payment` | Payables & receivables | noul | injected_error | verify | 12,855 | 1,556 | 755 | 54% | 53% |
| `split_purchase` | Payables & receivables | noul | arithmetic | compute | 15,357 | 813 | 1,529 | 61% | 55% |
| `card_merchant_category` | Payables & receivables | choice | publisher_field | classify | 15,631 | 1,534 | 1,348 | 36% | 7% |
| `payment_application` | Payables & receivables | choice | publisher_field | compute | 14,611 | 1,429 | 2,062 | 21% | 21% |
| `invoice_line_check` | Payables & receivables | noul | injected_error | compute | 20,000 | 1,906 | 6,172 | 55% | 51% |
| `invoice_paid_late` | Payables & receivables | noul | later_record | forecast | 10,838 | 1,189 | 2,691 | 70% | 51% |
| `audit_finding_part` | Audit & assurance | choice | publisher_field | classify | 20,000 | 2,207 | 1,521 | 85% | 22% |
| `audit_finding_recommendation` | Audit & assurance | choice | publisher_field | match | 20,000 | 2,291 | 1,588 | 80% | 26% |
| `questioned_cost_amount` | Audit & assurance | choice | injected_error | read | 1,689 | 130 | 92 | 34% | 34% |
| `audit_finding_repeats` | Audit & assurance | noul | later_record | forecast | 20,000 | 2,032 | 1,567 | 57% | 51% |
| `type_a_program_count` | Government & nonprofit accounting | score | arithmetic | compute | 12,000 | 1,231 | 1,087 | 81% | 33% |
| `real_type_a_threshold` | Government & nonprofit accounting | noul | arithmetic | verify | 5,000 | 486 | 554 | 50% | 50% |
| `real_low_risk_claim` | Government & nonprofit accounting | noul | arithmetic | verify | 5,000 | 485 | 248 | 50% | 50% |
| `exempt_return_form` | Tax | choice | arithmetic | classify | 16,000 | 1,586 |  | 89% | 51% |
| `uk_tax_topic` | Tax | choice | publisher_field | classify | 16,621 | 1,446 | 779 | 87% | 14% |
| `income_tax_on_wages` | Tax | choice | arithmetic | compute | 6,951 | 706 |  | 23% | 23% |
| `depreciation_deduction` | Tax | choice | arithmetic | compute | 7,167 | 695 |  | 22% | 22% |
| `ruling_subject` | Tax | choice | publisher_field | match | 2,326 | 259 | 168 | 59% | 26% |
| `federal_withholding` | Payroll | choice | arithmetic | compute | 5,925 | 605 |  | 23% | 23% |
| `payroll_tax_check` | Payroll | noul | injected_error | compute | 12,000 | 1,266 |  | 61% | 50% |

| Area | Families | Items | New |
|---|---|---|---|
| Bookkeeping & ledgers | 3 | 28,497 | 1,576 |
| Payables & receivables | 7 | 102,996 | 14,557 |
| Audit & assurance | 4 | 61,689 | 4,768 |
| Government & nonprofit accounting | 3 | 22,000 | 1,889 |
| Tax | 5 | 49,065 | 947 |
| Payroll | 2 | 17,925 | 0 |
| **Total** | **24** | **282,172** | **23,737** |

**Important decisions that are not covered**

I looked for data on tax appeals and company audits. For the others I did not make a separate search: none of the sources that I met holds the answer, and the reason given is my judgement.

- Bank reconciliation, revenue recognition, lease classification, accruals and cut-off: they need a company's bank statements, contracts and books together, and those are private.
- Reading payment terms out of a contract or a policy: built from UK payment reports and dropped (section 4).
- Writing off a receivable, granting credit to a customer: company records are private.
- Tax preparers' judgement calls (filing status, dependents, business or hobby, employee or contractor): returns are private, and rulings are too few for one question.
- Results of tax appeals: we built one family from the property tax appeals of a single Ohio county and dropped it (section 4). The larger sets, Cook County's, state no licence or refer to terms of use.
- Going concern and materiality: the outcome is on record, but the facts that the auditor weighed are not.
- State payroll tax, sales tax across states, value added tax returns: not tried.
- Which auditing standard a deficiency breaks (PCAOB inspection reports): the [terms of the site](https://pcaobus.org/privacypolicy) let anyone use the reports, but only without modification, so items cannot be cut from them.
- Whether published accounts will be restated: the record is at sec.gov, which we do not fetch from. Whether a finding is a material weakness is already a question in the finance part.
- Whether a group qualifies for tax exemption: not tried.

## 3. Sources

Used, all fetched on 30 December 2026. The row counts, hashes, number of addresses and first five addresses are in `accounting.lock.json`; the full queries are in the sector file.

| Source | Publisher | Licence | Rows kept | Field that gives the label |
|---|---|---|---|---|
| `la-checkbook-invoice-lines` | [Los Angeles City Controller](https://controllerdata.lacity.org/Purchasing/Checkbook-L-A-Data/pggv-e4fn) | [CC BY 4.0](http://creativecommons.org/licenses/by/4.0/legalcode) | 756,085 (every line paid from 1 July 2025 to 24 December 2026 that has a quantity, a unit price and a description) | Payment date and due date; the amounts of the line |
| `baton-rouge-checkbook` | [City of Baton Rouge, Parish of East Baton Rouge](https://data.brla.gov/Government/Open-Checkbook-BR/7qhq-wwsg) | Public domain | 574,690 | Object account |
| `baton-rouge-purchase-orders` | [the same](https://data.brla.gov/Government/Legacy-Purchase-Orders/54bn-2sqf) | Public domain | 34,360 | Quantity, unit price and total of the order line |
| `baton-rouge-employee-pay` | [the same](https://data.brla.gov/Government/City-Parish-Employee-Annual-Salaries/g9vh-zeiw) | Public domain | 37,498 | None: it gives realistic yearly pay for the tax and payroll rules |
| `delaware-card-transactions` | [State of Delaware](https://data.delaware.gov/Government-and-Finance/State-Employee-Credit-Card-Transactions/nurt-5rqw) | Public domain | 848,645 (fiscal years 2023 to 2027, to November 2026) | Merchant category description; date, merchant and amount |
| `kansas-city-vendor-payments` | Kansas City, Missouri: [2016](https://data.kcmo.org/Finance/Vendor-Payments-Calendar-Year-2016/4mdg-usvj), [2025](https://data.kcmo.org/Finance/Vendor-Payments-Calendar-Year-2025/u8bc-eqh2), [2026](https://data.kcmo.org/Finance/Vendor-Payments-Calendar-Year-2026/w3zd-mhbv) | Public domain | 344,113 | Vouchers listed under a payment number |
| `fac-single-audits`, `fac-audit-findings`, `fac-federal-awards` | [Federal Audit Clearinghouse, GSA](https://www.fac.gov/data/download/current/) | US government work | 417,839; 149,596; 824,112 | Answers on the form; the auditors' own headings; the list of earlier findings; amounts by program |
| `irs-exempt-organizations` | [IRS](https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf) | US government work | 113,899 | Subsection, foundation code, receipts, assets |
| `irs-written-determinations` | [IRS](https://www.irs.gov/written-determinations) | US government work | 3,200 | Index codes and their names |
| `treasury-ussgl-transactions` | [Bureau of the Fiscal Service](https://tfx.treasury.gov/tfm/supplements/ussgl/ussgl-part-1) | US government work | 874 | Accounts of each published entry |
| `hmrc-internal-manuals` | [HM Revenue & Customs](https://www.gov.uk/government/collections/hmrc-manuals) | Open Government Licence v3.0 | 23,720 | The manual in which a section stands; the day of its last update |
| `census-1990-names` | [US Census Bureau](https://www.census.gov/topics/population/genealogy/data/1990_census.html) | US government work | 94,293 (5,494 entries of given names, 88,799 surnames) | None: the lists find lines that may name a person |
| `tax-calculator-parameters` | [Policy Simulation Library](https://github.com/PSLmodels/Tax-Calculator) | [CC0](https://github.com/PSLmodels/Tax-Calculator/blob/master/LICENSE) | 27 | Rates and brackets by year, for the rules in code |

`pdftotext` (poppler) must be installed to fetch the Treasury and IRS documents.

**Completeness.** On 30 December 2026 the portals gave the same row counts as our files for both Baton Rouge ledgers, Baton Rouge pay, Delaware (each fiscal year), the three Kansas City years and Los Angeles, with the same filters. Of the federal awards file (1.35 GB) we keep the first 200 MB and the last 260 MB, and of those audits one in three: 22,806 audits of 2016 and 2017 and 25,227 of 2020 to 2026.

**Kansas City's two amounts.** In the file of 2016 `payment_amount` is the whole payment and `sum_amount` is one line of it. In the files of 2025 and 2026 it is the other way round. The code swaps them by year. After that the lines add up to the payment, to the cent, in 47,623 of 48,205 payments (2016), 29,565 of 30,245 (2025) and 29,640 of 30,296 (2026); only such payments are used.

### Dates

Each item carries the date of the record that settles its answer, where the source gives one:

| Families | Date |
|---|---|
| `payment_account_code`, `capital_or_operating`, `duplicate_payment` | Date of the cheque (for a list, the latest one) |
| `invoice_line_check`, `invoice_paid_late`, `payment_application` | Date of the payment |
| `card_merchant_category`, `split_purchase` | Date of the purchase (for a list, the latest one) |
| `po_invoice_mismatch` | Date of the order, 2010 to 2017 |
| The audit families, `type_a_program_count`, `real_type_a_threshold`, `real_low_risk_claim` | The day on which the clearinghouse accepted the audit. For `audit_finding_repeats` it is the audit of the next year, which holds the answer |
| `uk_tax_topic` | The day on which HMRC last updated the section. The first version can be much older |
| `ruling_subject` | The IRS's release date |

A cheque or a purchase is published some days or weeks after its date, so the date is the earliest possible one. Six families have no date on purpose. `income_tax_on_wages`, `depreciation_deduction`, `federal_withholding`, `payroll_tax_check` and `exempt_return_form` are worked out from a rule that is printed in the item, so nothing is to be remembered. `journal_entry_account` comes from a guide that is issued again each year, mostly unchanged; its date would make old entries look new.

**Rejected**

| Source | Reason |
|---|---|
| gao.gov, oversight.gov | Refused our neutral client (403 and 406). We did not try to get around it |
| Baby names of the Social Security Administration | ssa.gov answered "Access Denied" (403). We did not try to get around it and used the Census lists |
| sec.gov | Asks for a contact address, which this project never sends |
| Cook County Assessor, appeals | No licence stated |
| Cook County Board of Review | The licence field says "See Terms of Use" |
| New York City payroll and Tax Commission, Austin, Montgomery County | No licence stated |
| California purchase orders | The licence field is empty |
| PCAOB inspection reports | The [terms of use](https://pcaobus.org/privacypolicy), read on 30 December 2026, ask that the material is not modified |
| Los Angeles city funds (`ej7u-di9z`) | Only about 860 funds |
| Clermont County, Ohio, value appeals | Fetched, then dropped with its only family (section 4) |
| UK payment practice reports (Open Government Licence) | Fetched, then dropped with its three families (section 4) |

### Private persons

The ledgers are public, but their free text names people: trainees whose course the city paid, claimants, witnesses, tenants, home owners who got flood aid. A review of the first version found such a line. Since then code leaves a record out, with these rules (`person`, `firm`, `coded` and `named` in the sector file):

1. **A given name.** Any of 5,130 given names of three letters or more from the Census lists, wherever it stands. Exceptions are 155 that here are mostly months, places, goods or brands (*May*, *Dell*, *Kit*, *Florida*); they count when a surname stands beside them.
2. **A surname** beside an initial, beside a word that no list knows, after "for", "to" or "by", at the end of a line, or alone.
3. **A payment for one person**, whether named or not: tuition, stipends, claims, settlements, refunds, witnesses, jurors, reimbursements, travel, rent aid, relocation, home repair and flood aid, burials, medical records, evaluations, court matters, background checks. Also street addresses, case numbers, housing cases and payees behind a payment app. All 31,016 lines of the Los Angeles City Attorney are left out, because they carry the parties' surnames.
4. **In the Baton Rouge ledger every word must be known**: written in lower case in the audit findings, tax manuals or rulings, or used in lines of at least 15 payees. This catches names that no list holds.
5. **Payees.** A payee that is not plainly a business gets a number when the file is fetched, so its name is not in our copy (3,419 payees in Baton Rouge, 18,214 in Kansas City, 1,193 in Los Angeles). A business whose name holds a given name is not shown either, and an invoice number made of words drops the record.
6. **Audit findings and rulings** go when a capitalised given name stands before a capitalised surname, and rulings also when the letter is signed. The same goes for the UK tax guidance, with the shared check (below) as a second net.
7. **Tax-exempt organisations.** `exempt_return_form` shows the name of the organisation. Family trusts and foundations are left out: names with a given name, with an initial beside a surname, or with words such as "family", "estate" or "for the benefit of". That is 16,923 of 91,698 organisations.

When in doubt the line goes. The rules drop 37% of the lines of the Baton Rouge ledger, 28% of its purchase orders, 17% of the Los Angeles lines and 16% of the Delaware purchases, and many of these name nobody.

**What is left.** After the last build a separate script, which does not use the exceptions above, searched the finished items for any listed given name followed by another word:

| Family | Before: items | with a hit | Now: items | with a hit |
|---|---|---|---|---|
| `payment_account_code` | 24,000 | 3,267 | 19,754 | 844 |
| `capital_or_operating` | 12,732 | 2,483 | 5,364 | 303 |
| `po_invoice_mismatch` | 16,999 | 4,256 | 13,704 | 2,295 |
| `split_purchase` | 16,000 | 5,544 | 15,357 | 2,445 |
| `card_merchant_category` | 19,090 | 1,661 | 15,631 | 454 |
| `invoice_line_check` | 20,000 | 1,079 | 20,000 | 609 |
| `invoice_paid_late` | 13,816 | 1,768 | 10,838 | 516 |

I read 268 hits in the nine families with ledger text, drawn at random after the plainest words (goods, months, large firms) were set aside: 208 in the last build but one and 60 in the final items. In the audit findings and rulings I read all 33 hits that join a listed given name to a listed surname, again without plain words such as "Grant" and "Loan". None names a private person. They are goods and brands, months, places and streets, firms, and public bodies or programmes that are named after somebody. The first 208 did show one kind that is not a name: lines about raising private houses with flood grants, with house number and street. Rule 3 now covers them, and the ledger families were built again. A second search, for two neighbouring words that no list knows, was read in 228 samples, all goods and firms.

**The shared check.** `python -m instinctbench.private accounting` looks for a first name beside a surname, with a list of its own. On the first build with the rules above it marked 2,107 items. 642 were in `exempt_return_form` (names of family trusts and foundations, which my own search had not covered) and 102 in `uk_tax_topic` (taxpayers in published tax cases, people in HMRC's examples, a few officials). Both families were then built again with rules 6 and 7. Now it marks 1,363 items, and I looked at every different place:

| Family | Items marked | What they are |
|---|---|---|
| `payment_account_code`, `capital_or_operating` | 228, 85 | Three community centres of the city that are named after people |
| `split_purchase` | 523 | Three charter schools, a prison and a training centre of the prison service; two hotels |
| `card_merchant_category` | 322 | Two of the same schools, the prison, the training centre; a hotel |
| `type_a_program_count` | 204 | Official titles of federal programmes and laws |
| `audit_finding_part` | 1 | A misprint in the source, not a name |

These names stay on purpose: they are the names of public bodies, buildings and laws. A surname alone still stands in some tax cases in `uk_tax_topic`, and first names alone in HMRC's examples.

To build a ledger family you therefore also need the sources `census-1990-names`, `fac-audit-findings`, `hmrc-internal-manuals`, `irs-written-determinations`, `la-checkbook-invoice-lines` and `baton-rouge-checkbook`: they supply the word lists. The rules work on the items. The fetched files in `data/raw`, which are not published, still hold the free text of the ledgers as the publishers print it.

### The tax and audit rules, checked against what the publishers print

Each rule is code in the sector file, with its citation and year in the content of the item. `published_examples(folder)` runs the code against the text (`pdftotext -layout`) of the IRS files `i1040tt.pdf`, `p15t.pdf`, `p946.pdf` and `p501.pdf` from `https://www.irs.gov/pub/irs-pdf/`. The Type A line needs `data/raw/fac-single-audits.parquet`.

```bash
.venv/bin/python -c "from instinctbench.sectors.accounting import *; [print(*x) for x in published_examples('FOLDER')]"
```

| Check | Compared | Different |
|---|---|---|
| Internal Revenue Code section 1(j): 2026 Tax Table | 7,456 cells | 0 |
| Publication 15-T for 2027: wage bracket tables | 2,331 cells | 10 |
| Publication 946: example of office furniture, 7-year property | 8 years | 0 |
| Publication 946: Table A-1 | 45 cells | 0 |
| Publication 15 for 2027: Social Security and Medicare examples, wage bases of 2025 and 2026; [IRS questions on Additional Medicare Tax](https://www.irs.gov/businesses/small-businesses-self-employed/questions-and-answers-for-the-additional-medicare-tax), example 4 | 5 | 0 |
| [IRS chart of the Form 990 series](https://www.irs.gov/charities-non-profits/form-990-series-which-forms-do-exempt-organizations-file-filing-phase-in): the limits of its rows | 6 | 0 |
| The same rule against the IRS's own filing code: Form 990-N or a longer form | 37,684 organisations | 158 |
| 2 CFR 200.520: low-risk status ruled out by an earlier audit, against the answer on the filed form | 29,639 forms | 2,544 |
| Publication 501: Table 1 amounts | 9 | 0 |
| 2 CFR 200.518(b)(1): Type A threshold in filed single audits | 414,764 forms | 12,314 |

The 10 cells that differ are all in the table for daily pay, by 2 to 4 cents next to a rounding edge. No family uses daily pay. The IRS sets its filing code from normal receipts and the rule here uses one year, which may explain the 158. No worked examples of 2 CFR 200.520 were found, and the site of the federal regulations refused our client (406), so the rule is tested only on filed forms. The 2,544 forms claim low-risk status although an earlier audit on record rules it out; `real_low_risk_claim` is drawn from such forms. The 12,314 forms are filers' own figures that do not follow the rule; `real_type_a_threshold` is drawn from them, after thresholds that a large loan program could explain are left out.

## 4. Reading log

This is an AI system's reading, not an accountant's. For each family I printed 10 test items at a time without the answers, wrote my answers to a file, and only then opened the key. "Disagreements" counts the items where my answer was not the label. No label was changed because of the reading: a fault was either fixed by a rule for all items, or the family was dropped.

For several families I first opened the key without having written my answers down. Those readings are not counted. I read a new sample of 10 for each of them. In the last round (the new and changed families) I noted my answers before I opened the key, but not always in a file.

| Family | Items read | Disagreements | What I found, and what changed |
|---|---|---|---|
| `payment_account_code` | 10 | 1 | Reconditioning a motor of an ambulance service: I said plant equipment, the city used motor vehicles. Hard but fair. Lines with a person's name, address or telephone number are now left out (section 3) |
| `capital_or_operating` | 32 | 1 | "Phase 7" of a library stood in an account for low-value equipment that is only tracked. That account is neither capital nor expense, so it is now left out. The name of the fund often said "capital projects"; removed. 0 of 10 in the sample after the change, and 0 of 12 after the rules on private persons, which left fewer than half of the items |
| `journal_entry_account` | 10 | 1 | The entry for deflation on inflation-indexed securities credits Fund Balance With Treasury. Hard but fair |
| `card_merchant_category` | 40 | 8 | Ten in the version with 10 answers (2 missed), 30 in the version with 37 (6 missed). Some misses are mine (a parts shop, a parks supplier); others are odd codes of the card network: *The Economist* under advertising, a maker of 3D-printer supplies under clothing. They stay, because the question asks what the network recorded |
| `po_invoice_mismatch` | 20 | 0 | Some orders showed the name, email address or telephone number of a contact; such lines are now left out. Many one-line orders made the family too easy; now fewer |
| `duplicate_payment` | 10 | 0 | |
| `split_purchase` | 30 | 0 | The code broke its own definition: one purchase over the limit hid a split among the smaller ones of that day. Fixed; the second sample was read after the fix and the third after the new year of data |
| `payment_application` | 30 | 0 | 68% of the payments of 2016 settled one voucher, which is a look-up. Now three in four of those are left out, and most items need two or more vouchers. With the first version of the new years only one-voucher payments were left; that is how the exchanged amounts were found (section 3) |
| `invoice_line_check` | 20 | 0 | Worked by hand. The second sample is from the new data |
| `invoice_paid_late` | 20 | 11 | A forecast. I did no better than a coin in either sample. The first try with the newest payments leaked: a slice cut by payment date holds an old invoice only if it was paid late, so the month told the answer. Now every line paid since 1 July 2025 is fetched, and only invoices dated from that day and due at least 90 days before the last payment on record are used. Late payments are then 45% to 55% of the items of every month but the last (September 2026: 32% of 34), and the month alone predicts 51% of test items. What does carry a signal is habit: the supplier alone, learned from the training items, predicts 71%, the department 65%. A reader who does not know this city's habits can do little |
| `audit_finding_part` | 20 | 2 | Both in the first sample, between neighbouring parts (condition against cause, condition against effect). Auditors are not strict about the borders. Text of the next part ran on in some passages; now cut at the next heading inside the text. 0 of 10 in a new sample after that fix |
| `questioned_cost_amount` | 42 | 0 | New. No wrong answers, but the reading found four faults, all fixed by rule: "$2" cut out of "$2.7 million" stood among the options; a removed amount could still be worked out to within $2; a second bullet under the same heading gave a second fair answer; and an empty heading "Questioned costs:" gave the removal away. The last ten were read after the last fix. Code also checked all 327 items in which the record does not say: the removed amount is nowhere left in the text or among the options |
| `audit_finding_recommendation` | 20 | 0 | Some recommendations stopped in mid-sentence; now left out. In some items two options are alike ("submit on time" in other words), and only the wording tells them apart |
| `audit_finding_repeats` | 10 | 2 | A forecast. One item carried the auditor's later comment that the finding was "cleared". Such comments and "finding resolution status" lines are now cut in the three finding families, and all three were built again after this reading |
| `type_a_program_count` | 20 | 0 | Replaces a yes/no version in which a cheap classifier got 98%. Read again with both versions of the rule |
| `real_type_a_threshold` | 20 | 0 | Now also for fiscal years under the new rule, and the item prints both versions, so the reader must pick one by date. 635 of the forms under the new rule still state the old $750,000. Differences below 1% are left out: $999,998 is a habit of data entry and not a mistake worth finding |
| `real_low_risk_claim` | 20 | 0 | |
| `exempt_return_form` | 10 | 0 | Read before family trusts and foundations were left out (section 3). Without them fewer private foundations are left, and a cheap classifier on the numbers now gets 89%, up from 82% |
| `uk_tax_topic` | 10 | 0 | Sections with an email address are now left out |
| `ruling_subject` | 20 | 0 | The first version drew wrong subjects at random and was too easy. They now come from the ten nearest Code sections and from the whole index. "Exceptions" and similar names that say nothing are left out |
| `income_tax_on_wages` | 10 | 0 | Worked by hand |
| `depreciation_deduction` | 10 | 0 | Worked by hand. Code draws the property class, and the real name of the asset sometimes contradicted it. The name is now left out |
| `federal_withholding` | 10 | 0 | Worked by hand |
| `payroll_tax_check` | 10 | 0 | Worked by hand. The first version had mistakes that a classifier could see (67% against 51%); the slips are now smaller |

### Families built and dropped

| Family | Why |
|---|---|
| `standard_payment_terms` (UK payment reports) | The number in the form often did not follow from the text. After the unfair items were removed by rule, the smallest number of days in the text was always the answer, so nothing was measured |
| `real_payment_report_error` (UK) | Of the 426 reports whose three shares do not add up to 99, 100 or 101, 178 say 0% in every band, and the rest add up to 98 or 102. The official form seems to accept 98 to 102, and rounding down gives 98, so an error is not proven |
| `payment_practice_next_report` (UK) | A forecast in which no cheap method beat the commonest answer; we could not show that the text holds a signal |
| `property_value_appeal` | One county, 2,723 items |
| `uk_guidance_title` | Repeats the finance family that matches a regulation to its heading |
| `low_risk_auditee`, `audit_submitted_on_time` | The same rule as `real_low_risk_claim`, with facts that a word classifier solves at 87% to 90% |
| `trial_balance_check` (Connecticut towns) | Adding up two columns. It came close to the balance checks of the finance part, and only 2,546 items were possible. Its source was dropped with it |
| `invoice_age_bucket` | Counting days on a template: code set the report date, and little of the invoice mattered |
| `gross_pay_check` | Adding up one column, which `invoice_line_check` and `payroll_tax_check` test in a more useful setting |
| `auditor_changes` | No decision that somebody takes depends on it |
| `type_a_program` | A cheap classifier got 98% |
| Never built: guidance against statement, totals of a grant schedule, "must this organisation file" | The first two repeat finance families; the third was a template |

The three UK payment families were the only users of the payment practices export (117,466 reports, Open Government Licence), so that source was dropped too.

### The gate

`python -m instinctbench.check accounting`, with the second build, on 30 December 2026: 0 of 24 families fail, and the second build gave the same items. All six demands, all four origins and all three types are covered. Unit tests: 23 run, 4 skipped because they need the released data, 0 failures. All items of the two `real_` families count as test items; the table in section 2 shows only the share that the gate assigns to the test split.

### LOOK lines of the gate, and why they stand

| Family | Line | Reason |
|---|---|---|
| `capital_or_operating` | one label is 75% of the items | Few invoice lines go to capital accounts, and the rules on private persons leave 1,341 of them. There are three "no" for each "yes", the most that the family allows. |
| `journal_entry_account` | 3379 items | The Treasury guide has only 874 transactions. |
| `journal_entry_account` | no item has a date | On purpose: the guide is issued again each year, mostly unchanged (see "Dates" in section 3). |
| `questioned_cost_amount` | 1689 items | Only findings that state one amount of questioned costs, no projected amount, and at least two other amounts can be used. |
| `ruling_subject` | 2326 items | 3,200 rulings were fetched, and each gives one item at most. |
| `payment_account_code`, `capital_or_operating`, `split_purchase`, `card_merchant_category`, `type_a_program_count`, `audit_finding_part` | items may name a person | Public buildings, schools, prisons, hotels and titles of federal programmes; one misprint. Section 3, "Private persons". |
| `payroll_tax_check` | no item has a date | On purpose: the rates and the wage base are printed in the item. |

## 5. Limits

- **US public bodies.** The ledgers belong to four US public bodies (Los Angeles, Baton Rouge, Delaware and Kansas City), and the federal journal entries to a chart of accounts that companies do not use. A company codes the same purchase to other accounts. `uk_tax_topic` is the only family from outside the United States.
- **The label is what the publisher recorded, not what is right.** `payment_account_code`, `capital_or_operating` and `card_merchant_category` hold clerks' and card networks' mistakes. Nobody has measured how many.
- **Errors put in by code** (`po_invoice_mismatch`, `duplicate_payment`, `invoice_line_check`, `payroll_tax_check`) are one clerical slip at a time. Real mistakes can come together or be made on purpose.
- **What code removed.** In `questioned_cost_amount` "The record does not say" is right only where code took out the sentences with the amount. A real finding that is silent may read differently. The removal is by the amount and not by meaning, so a remaining sentence can hint that money must be repaid; it never states how much, and code checks that the amount cannot be had by adding or subtracting the amounts left. The class is easier than it looks: with the statement the words "questioned cost" often go too, and a rule that only looks for these words tells the two kinds apart in 1,605 of 1,689 items. Judge a model on this family by whether it picks the right amount as well.
- **Code sets part of the scene** in `split_purchase` (the limit), `income_tax_on_wages` and `federal_withholding` (filing status, credits, and a multiple of the pay for some), `depreciation_deduction` (class and years). The content gives all that is needed, and the rule is real, but the case is not a real person's.
- **Rules have years.** The rates, thresholds and schedules are those printed in each item. 2 CFR 200.518 changed for fiscal years that began on or after October 1, 2024: `type_a_program_count` prints the version that applies, and `real_type_a_threshold` prints both.
- **Low-risk claims.** The content states four of the five conditions in 2 CFR 200.520. The fifth, about findings in the earlier audits' federal programs, is left out, so "yes" means that the facts shown do not rule the claim out. The forms do not say whether a deadline was extended, so late submission alone is never the reason for a "no". A state law that lets auditees use another basis of accounting is not on the form either; an item could then be unfair.
- **People.** Names of employees, jurors, cardholders and contacts are not fetched where the publisher has a field for them. Free text is filtered by rule (section 3, "Private persons"). The rules rest on lists from 1990 and on words, so a name that is also an ordinary word, or a rare one in the Los Angeles, Delaware or purchase order text, can still slip through; the reading found none. The filter also changes the mix: payments for people, legal costs and firms with a person's name are missing from the items, so do not read them as a picture of what a city buys.
- **Late payments near the end of the record.** An invoice counts only if it has been paid. Of the late payments 11% come more than 90 days after the due date, so for the newest invoices a few of the latest payments are not on record yet.
- **Balanced answers.** Late payments, duplicate payments and errors are far rarer in real life than here: 9.3% of the usable Los Angeles invoices were paid late, and once the cases that the facts leave open are taken out, 0.6% of the filed thresholds and 1.6% of the low-risk claims were wrong. In the items it is about half. Check any threshold on your own data.

**Added on December 30, 2026, after the models had answered.** `questioned_cost_amount`: nine items were left out whose sentence gives a total and the federal part of it.
