---
# Money. Private by default.
# Field names follow PDC base fields where one exists.
# % = share of 72 real grant forms that ask (see evidence/field-counts.md).
type: Finances
title: Finances of <organization name>
organization: ./organization.md
access: private
generated:
  by: human:<creator-id>
  at: '<YYYY-MM-DDTHH:MM:SSZ>'
currency:                            # ISO 4217, e.g. USD
fiscal_years:                        # one entry per completed year
  - organization_fiscal_year:        # e.g. FY2025
    organization_total_revenue:      # 57%
    organization_total_expenses:     # 44%
    organization_total_assets:
    organization_total_liabilities:
    source:                          # a sources id: audit, tax filing, management accounts
organization_operating_budget:       # 60%; the current year's budget
organization_operating_budget_year:  # no PDC field; which year that budget covers
projected_revenue:                   # no PDC field
revenue_sources:                     # 33%; amounts, not percentages; no PDC field
  - fiscal_year:
    source_type:                     # individuals | foundations | government | corporate | earned | events | other
    amount:
significant_other_funders: []        # names of other major funders
sources: []
---

# Budget narrative

<!-- How the budget is built and anything a funder should know about it. -->

# Provenance
