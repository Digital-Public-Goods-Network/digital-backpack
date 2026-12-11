# Impact data capsules (GM-3)

An impact data capsule is a structured data file a backpack can carry. It holds an organization's impact data in a machine-readable structure.

Software can read a capsule directly and deterministically, without an AI translation step. Capsules also give AI tools exact numbers to ground 
their answers in. Combining the context in the backpack's markdown pages with the structured data in a capsule gives AI tools a strong 
foundation for accurate answers.

Impact data capsules are an open format developed and maintained by [Common Approach to Impact Measurement](https://www.commonapproach.org/).

This is an optional file to include in a backpack.

## Adding a capsule to a backpack

Add a capsule the same way as any other document:

1. Add one page in `documents/` using the existing
   [document template](../grant-applications/templates/document.md), with
   `kind: impact data capsule`.
2. Add one line for it in `documents/index.md`.

The page would looks like this:

```yaml
type: Document
title: FY2025 impact data capsule
organization: ../organization.md
kind: impact data capsule
period: FY2025
resource: ../../files/riverbend-fy2025.capsule.json   # or a URL
sha256: <hash of the file's bytes>
access: public
```

See [example/documents/](example/documents/) for a full page. In a registry, the capsule can
also be listed as its own item with its own URL.

## How results.md maps

| results.md | Impact data capsule |
|---|---|
| `organization` | Organization |
| `period.start`, `period.end` | Start and end of each report |
| `people_served.*` | One indicator per count, with a report for the period |
| `outputs[]` (`name`, `value`, `unit`) | Indicator (name, unit) and its report (value) |
| `proposal_results[].name` | Outcome |
| `proposal_results[].definition`, `method` | The indicator that measures the outcome |
| `proposal_results[].value`, `unit` | The indicator's report for the period |
| `proposal_results[].of` | No matching field yet; stays in `results.md` |
| `sources` | Stays in `results.md` |

## Tooling

[backpack-capsule](https://github.com/commonapproach/backpack-capsule) (MIT, npm) converts
between backpack pages and capsules in both directions. It is deterministic: no LLM, no API
key, and the same input always gives the same output.

## Open questions

1. Is a page in `documents/` enough, or should `results.md` also point to the capsule?
2. When an organization edits `results.md`, what (process/tool) keeps the capsule in sync?

## Credits and licenses

- Impact data capsules and backpack-capsule: Common Approach to Impact Measurement.
- Riverbend Food Pantry is the fictional organization from the
  [grant-applications example](../grant-applications/example/riverbend-food-pantry/). The
  example page here points to that backpack.
- Everything in this folder: MIT (see [LICENSE](LICENSE))
