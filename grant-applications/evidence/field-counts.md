# How often grant applications ask for each GM-1 field

*Backpack Creation working group · draft · 2026-10-23 · counts from TAG's "100 Forms in 100 Days" data*

## What was counted

TAG and GrantAdvisor collected real grant application forms from US, Canadian, UK, and EU
funders in 2021 and published the questions as open data (CC BY 4.0, attributed to the
Technology Association of Grantmakers). The public release links its 3,579 questions to **94
anonymized forms**. TAG's reports say 133 forms were collected; the release doesn't explain the
difference. Twenty-two of the 94 have fewer than 20 questions and look like fragments, so shares
are also given for the **72 fuller forms**.

For each field the backpack might hold, [`count_fields.py`](count_fields.py) counts how many forms ask
for it at least once, using keyword patterns. Spot checks of matched questions for each field
were mostly correct, with some noise either way. Treat the numbers as rough, good for ranking
fields, not for decimals.

**Backpack column:** *fills* means the same answer works for every funder. *Drafts* means the
backpack's organization-level content gives a starting answer, but the question is often asked
about the specific project. *Needs you* means the field is specific to one application.

## Results, by share of the 72 fuller forms

### Fields the backpack fills

| Field | Fuller forms | All 94 forms |
|---|---|---|
| Contact person (name, email, phone) | 65% | 51 (54%) |
| Audit / financial statements / 990 | 64% | 50 (53%) |
| Organization operating budget | 60% | 49 (52%) |
| Fiscal year | 47% | 38 (40%) |
| Fiscal sponsor | 47% | 35 (37%) |
| Board members / list | 42% | 33 (35%) |
| Tax ID / registration number | 38% | 28 (30%) |
| Organization name | 36% | 29 (31%) |
| Programs and services | 36% | 27 (29%) |
| Website | 35% | 27 (29%) |
| Legal / tax-exempt status | 32% | 24 (26%) |
| Executive director / CEO | 32% | 25 (27%) |
| Mission statement | 29% | 22 (23%) |
| Staff counts | 26% | 20 (21%) |
| Address | 24% | 18 (19%) |
| Volunteers | 22% | 16 (17%) |
| Determination letter / W-9 | 19% | 14 (15%) |
| Past results / accomplishments | 17% | 12 (13%) |
| Year founded / history | 15% | 11 (12%) |
| Staff demographics | 15% | 11 (12%) |
| Board demographics | 12% | 10 (11%) |
| Social media | 10% | 7 (7%) |
| Board size | 10% | 8 (9%) |
| Other policies (conflict of interest, data security, ...) | 10% | 7 (7%) |
| Annual report | 8% | 6 (6%) |
| Other listings (UEI/DUNS, Candid/GuideStar) | 7% | 5 (5%) |
| Nondiscrimination policy | 7% | 6 (6%) |
| Theory of change / logic model | 6% | 4 (4%) |
| Board giving | 6% | 4 (4%) |
| Reserves / cash on hand | 4% | 3 (3%) |
| Prior grants from this funder | 3% | 2 (2%) |

### Fields the backpack drafts

| Field | Fuller forms | All 94 forms |
|---|---|---|
| Evaluation / how success is measured | 61% | 45 (48%) |
| Revenue / income | 57% | 44 (47%) |
| Partners / collaborators | 53% | 40 (43%) |
| Geography served | 51% | 42 (45%) |
| Expenses | 44% | 34 (36%) |
| Populations served | 33% | 30 (32%) |
| Equity / DEI | 33% | 30 (32%) |
| Funding sources / other funders | 33% | 26 (28%) |
| Number of people served | 33% | 28 (30%) |
| Need or problem addressed | 29% | 25 (27%) |
| Key staff bios / resumes | 28% | 20 (21%) |
| Demographics of people served | 14% | 11 (12%) |

### Fields only the grants manager can answer

| Field | Fuller forms | All 94 forms |
|---|---|---|
| Project / grant budget and use of funds | 58% | 47 (50%) |
| Amount requested | 51% | 42 (45%) |
| Project timeline / dates | 51% | 41 (44%) |
| Signature / attestation | 18% | 13 (14%) |
| How did you hear about us | 12% | 10 (11%) |

## What this means for the GM-1 MVP

1. **Money is the biggest block the backpack can fill.** Financial statements, operating budget,
   fiscal year, revenue, and expenses each appear on roughly half or more of the fuller forms.
   The documents half of this overlaps with FO-1 ("attach verified documents once").
2. **Fiscal sponsor is a sleeper.** It's on nearly half of the fuller forms, usually as
   several fields: name, tax ID, contact, and agreement letter. The backpack needs a clear place
   for all four.
3. **Much of the value is drafting, not exact filling.** Evaluation, partners, geography, and
   revenue are among the most common questions, but they're often asked about the project. The
   fill report's "adapted, please review" and "draft offered" statuses are the main case, not an
   edge case.
4. **Basic identity fields are on only about a third of forms.** That covers name, tax ID,
   address, and mission. Most likely, grant portals collect the organization profile when an
   account is created, and TAG gathered the application forms themselves. If so, filling the
   portal's profile at sign-up matters as much as filling the application. That's worth
   checking with the Consuming group.
5. **Some fields in our draft are rare.** Theory of change, reserves, board giving, other
   listings, social media, and specific policies each appear on 10% or fewer of forms. They can
   stay optional and out of the MVP.
6. **About half of forms ask for the project budget, amount, and timeline.** The backpack can't
   fill these, which is why the fill report needs a clear "needs you".

## Caveats

- The forms are from 2021, mostly North American, and are the downloadable versions, which may
  leave out portal registration fields.
- Keyword patterns miss questions phrased in unexpected ways. For example, "Tell us about your
  organization" often covers the mission without using the word, so mission is likely
  undercounted.
- A form counts as asking for a field if any one question matches. The count doesn't reflect
  how prominent or detailed the question is.
- To check any number, run `python3 evidence/count_fields.py --samples "<field>"` to read
  the questions it matched.
