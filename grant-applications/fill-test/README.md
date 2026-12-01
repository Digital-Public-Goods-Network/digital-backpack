# Fill test: one real grant application, filled from the example backpack

**Result:** the luggage tag alone fills 2 of the form's 37 questions. With the GM-1 files
added, the [example backpack](../example/riverbend-food-pantry/backpack/) fills 20 as they are
and drafts 6 more for review. The remaining 11 are about this specific request, are the
funder's own forms, are optional, or ask something the backpack doesn't hold yet.

| | Luggage tag only | With GM-1 files |
|---|---|---|
| Filled as is | 2 | 20 |
| Drafted, please review | 0 | 6 |
| Needs you | 35 | 11 |

## How this was done

- **The form** is anonymized form `12199916` from TAG's #FixTheForm dataset of real 2021 grant
  applications (see [../evidence](../evidence/)). It's a general foundation application with
  38 fields; one is a section heading, leaving 37 questions. The questions are listed in the
  order of their IDs in the dataset, which roughly follows the form. Question text is
  shortened.
- **The filling was done by hand,** to show what a filler would do and what the fill report
  would say. It is not software.
- **Two passes:** once with only the luggage tag (`organization.md`, in the proposed format:
  name, country, registration, website, references), and once with the GM-1 files added.

## The fill report

| # | The form asks | Luggage tag only | With GM-1 files | Answer comes from |
|---|---|---|---|---|
| 1 | EIN number | Filled · IRS record | Filled · IRS record | organization.md |
| 2 | NTEE code (select one) | Needs you | Filled · IRS record | profile.md |
| 3 | Organization street address | Needs you | Filled · website | profile.md |
| 4 | City, state, ZIP code | Needs you | Filled · website | profile.md |
| 5 | Organization website | Filled · from the org | Filled · from the org | organization.md |
| 6 | Organization primary phone number | Needs you | Filled · website | profile.md |
| 7 | Organization description: mission, key programs, recent achievements | Needs you | Drafted: mission, programs and achievements combined and shortened | narrative.md, programs.md |
| 8 | How the community's demographics and lived experience are reflected in board, staff and volunteers | Needs you | Drafted from the equity section and counts | narrative.md, people.md |
| 9 | Actual total revenue, last completed fiscal year | Needs you | Filled · FY2025 audit ($431,900) | finances.md |
| 10 | Projected total revenue, current fiscal year | Needs you | Filled · from the org ($452,000) | finances.md |
| 11 | Organizational budget narrative | Needs you | Filled · from the org | finances.md |
| 12 | Head of organization | Needs you | Filled · from the org | contacts.md |
| 13 | Grant request contact | Needs you | Filled · from the org | contacts.md |
| 14 | Board chair | Needs you | Filled · from the org | people.md |
| 15 | Have you spoken with a foundation staff member about this submission? | Needs you | Needs you: this request | — |
| 16 | Geographic area(s) served | Needs you | Filled · from the org | programs.md |
| 17 | Age group(s) to be served by this grant | Needs you | Drafted: the org-wide age groups; confirm for this grant | programs.md |
| 18 | Primary age group to be served | Needs you | Drafted from the counts of people served by age | results.md |
| 19 | Primary population | Needs you | Filled · from the org | programs.md |
| 20 | Describe the specific population your organization intends to reach | Needs you | Filled · from the org | programs.md |
| 21 | More information on the population and community you serve | Needs you | Drafted from who we serve, the need statement and counts | programs.md, narrative.md, results.md |
| 22 | What challenge or need does your organization address, and at what scale? | Needs you | Filled · from the org | narrative.md |
| 23 | How has COVID-19 affected this challenge? | Needs you | Needs you: not in the backpack (the answer can be saved back) | — |
| 24 | Goals and activities for the first 12 months of the grant | Needs you | Needs you: this request | — |
| 25 | What outcomes would mean success after 12 months? | Needs you | Needs you: last year's outcomes offered as a baseline | results.md |
| 26 | How do you assess how the work is going, and use what you learn? | Needs you | Drafted from how we measure | results.md |
| 27 | Challenges that could affect your timeline or success | Needs you | Needs you: this request | — |
| 28 | Anything else we should know? | Needs you | Needs you: optional | — |
| 29 | May the foundation share your application with other donors? | Needs you | Needs you: this request | — |
| 30 | Demographics form | Needs you | Needs you: the funder's own form | — |
| 31 | Organizational operating budget (attachment) | Needs you | Filled · FY2026 operating budget | documents/ |
| 32 | Fiscal sponsor letter, if fiscally sponsored | Needs you | Filled · not applicable, no fiscal sponsor | profile.md |
| 33 | One additional attachment of your choice | Needs you | Needs you: optional | — |
| 34 | Describe the specific population you intend to reach (asked again, as a narrative) | Needs you | Filled · same answer as 20 | programs.md |
| 35 | Partners core to your work | Needs you | Filled · from the org | partners.md |
| 36 | Attach the demographics form | Needs you | Needs you: the funder's own form | — |
| 37 | Optional attachment | Needs you | Needs you: optional | — |

## What it shows

- **The luggage tag isn't meant to fill applications, and it doesn't.** It answers two
  questions, the EIN and the website. Grant applications need the use-case files.
- **The form never asks for the organization's name.** The funder's portal probably
  collected it at sign-up, as the field counts suggest for many forms. Filling the portal's
  sign-up profile matters too.
- **Repetition is real.** The form asks about the population served four times (19, 20, 21, 34),
  as TAG's research found across forms. A backpack answers once and the filler reuses the answer.
- **Drafts are a big share.** Six answers start from the backpack but need the grants manager
  to adapt them, so the fill report has to make "drafted, please review" obvious.
- **What's left is genuinely the grants manager's job:** the request itself, the funder's own
  forms, and optional extras.

## Limits

- **Best case.** The example backpack is fictional and complete, so 20 of 37 is roughly a
  ceiling for a well-filled backpack, not a prediction for a real one.
- **Not a blind test.** The templates come from TAG's field counts, but the example content was
  written after this form was chosen.
- **One form, from 2021.** The test needs more forms, real nonprofits, and a person timing it
  against filling by hand.
- **No software.** The statuses are what a fill report would show; no software filled anything.

Question text adapted from TAG's #FixTheForm dataset, © Technology Association of Grantmakers,
CC BY 4.0.
