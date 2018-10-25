# المذكرة التفسيرية لدستور مملكة البحرين (explanatory memoranda)

The preamble of the Constitution of 14 February 2002 attaches an explanatory memorandum and makes it the reference
for interpreting the Constitution's provisions ("وأرفقنا به مذكرة تفسيرية يُعتبر ما ورد فيها مرجعاً لتفسير
أحكامه"). The Legislation and Legal Opinion Commission publishes it on one page with the memoranda of the later
amendments:

| File | Memorandum | Dated |
| --- | --- | --- |
| `2002.md` | مذكرة تفسيرية لدستور مملكة البحرين المعدل الصادر في سنة 2002 | 2002-02-14 (with the Constitution) |
| `2012.md` | المذكرة التفسيرية لتعديلات دستور مملكة البحرين الصادرة سنة 2012 | 2012-05-03 (amendments in force) |
| `2018.md` | المذكرة التفسيرية لتعديل المادة (91) من دستور مملكة البحرين الصادر سنة 2018 | 2018-10-25 (amendment in force) |

The page carries no memorandum for the 2017 amendment of article 105(b). Each memorandum was added in its own
commit, dated on the day the text it explains came into force.

- Source: <https://www.lloc.gov.bh/page/مذكرة%20تفسيرية%20لدستور%20مملكة%20البحرين> (page updated 25 April 2025),
  retrieved 2026-12-10; sha256 of the page `80eb692a177c107d838ee25b028267ee288b44ecbbd2874ad068dcdb3e025906`.
- One paragraph per paragraph of the source; headings as in the source; the "* * * *" separators between the
  memoranda are not kept. Every paragraph was checked against the page (292/292).
- Reproduce: `python -X utf8 tools/constitution/append.py texts` (tools/constitution/memorandum_charter.py).
