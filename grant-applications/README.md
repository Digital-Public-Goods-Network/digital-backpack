# Grant applications (GM-1)

Suggested backpack pages for filling out grant applications. This is user story GM-1 from the
creation group:

> As a grants manager, I want to auto-fill funder applications directly from our backpack and
> see which fields were populated so that I can apply to more opportunities with the same staff
> capacity.

Nothing here is required. These pages help a backpack answer grant forms more exactly than a
pile of documents would. They sit next to the luggage tag (as proposed in
[PR #1](https://github.com/Digital-Public-Goods-Network/digital-backpack/pull/1)) and use the same format: markdown
files with YAML frontmatter (OKF). Field names follow the
[Philanthropy Data Commons](https://philanthropydatacommons.org/base-fields-list/) (PDC) base
fields where one exists.

## What's here

| Folder | What it is |
|---|---|
| [templates/](templates/) | Blank pages, with how often real grant forms ask for each field |
| [example/riverbend-food-pantry/](example/riverbend-food-pantry/backpack/) | A filled-in example for a fictional food pantry |
| [fill-test/](fill-test/README.md) | One real grant form, filled from the example |
| [evidence/](evidence/field-counts.md) | How often 94 real grant forms ask for each field, plus the script and TAG's data |

## The pages

| Page | Holds | Access |
|---|---|---|
| `profile.md` | Legal name and status, address, phone, website, fiscal year, fiscal sponsor | public |
| `narrative.md` | Mission, statement of need, history, recent achievements, equity | public |
| `contacts.md` | Contacts by role: executive director, grants, board chair, finance | private |
| `programs.md` | Programs, where they run, and who they serve | public |
| `finances.md` | Revenue and expenses by year, current budget, funding sources | private |
| `people.md` | Board, staff and volunteer counts | public |
| `results.md` | People served, outcomes, and how they're measured | public |
| `partners.md` | Partners and their roles | public |
| `documents/` | One page per document: audit, budget, determination letter, W-9 | per document |

## What real grant forms ask

From TAG's #FixTheForm data (share of 72 fuller forms):

| The backpack can answer | | Only the grants manager can | |
|---|---|---|---|
| Contact person | 65% | Project budget | 58% |
| Financial statements or audit | 64% | Amount requested | 51% |
| Evaluation approach | 61% | Project timeline | 51% |
| Operating budget | 60% | | |
| Revenue | 57% | | |
| Partners | 53% | | |
| Geography served | 51% | | |
| Fiscal year, fiscal sponsor | 47% | | |
| Board list | 42% | | |

## Fill test

One real 37-question application, filled by hand from the example:

| | Luggage tag only | With these pages |
|---|---|---|
| Filled | 2 | 20 |
| Drafted for review | 0 | 6 |
| Left for the grants manager | 35 | 11 |

It's a best case: one form, done by hand, with a complete fictional backpack.

## Open questions

1. Do current projects and funding requests belong in the backpack?
2. Do fiscally sponsored projects get their own backpack, or a page in their sponsor's?
3. Should the backpack store short and long versions of its narrative, or let the filler shorten it?
4. When a grants manager writes a new answer, should it be offered back to the backpack?
5. Should contacts be named people, or roles only?
6. When a grants system has pulled a backpack, how does it hear about changes?

## Credits and licenses

- `evidence/data/`: Technology Association of Grantmakers, CC BY 4.0
- `example/riverbend-food-pantry/backpack/about.md`: from the nonprofit-backpack example, MIT
  (see the NOTICE in that folder)
- PDC field names are from the copy of PDC's list in TechSoup's okf-civic-sample; worth
  checking against PDC's own list.
- Everything else: MIT (see [LICENSE](LICENSE))
