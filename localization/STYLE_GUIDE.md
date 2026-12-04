# Localization layout rules

Owner requirement (2026-12-02): never split an individual word across lines or insert an
automatic hyphen in localized layouts. Move the whole word onto the next line.

- Use normal word-boundary wrapping, `hyphens: none`, and `overflow-wrap: normal`.
- Do not add soft hyphens, `<wbr>`, `word-break: break-all`, or `overflow-wrap: anywhere`.
- Accommodate translations with wider/fewer grid columns, flexible heights and normal
  responsive heading sizes. Do not clip text or use tiny fonts to force it into a box.
- For scripts that do not use spaces, retain the language's ordinary line-break rules;
  do not insert artificial hyphens or new separators into translated copy.
- Approved English source text and its original layout remain unchanged.

Verified example: Russian Pricing heading at desktop and 390px viewport. Each word has
one DOM Range client rectangle (no split); mobile page has no horizontal overflow.

Desktop footer: at widths above 760px, keep Menu, Navigation and Social in one row.
Use tighter gaps and a wider Navigation column rather than moving Social below the other
columns. Japanese at desktop and German at 1024px were checked: all three top coordinates
match and the page has no horizontal overflow. Keep the mobile layout responsive.

Russian terminology (owner-approved): Icon = «иконка», Icons = «иконки». Use the appropriate declension; do not use «значок/значки» in Russian translations.
