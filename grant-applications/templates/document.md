---
# One file per document, in documents/. `kind` uses a PDC field name where one exists,
# e.g. organization_financial_statements or organization_irs_tax_letter_document.
# % = share of 72 real grant forms that ask (see evidence/field-counts.md).
type: Document
title: <e.g. FY2025 audited financial statements>
organization: ../organization.md
kind:
period:                      # e.g. FY2025
issued:                      # date on the document
expires:                     # when funders will want a newer one, if ever
resource:                    # where the file lives: a path into files/ or a URL
sha256:                      # hash of the file's bytes
access: private
generated:
  by: human:<creator-id>
  at: '<YYYY-MM-DDTHH:MM:SSZ>'
---
