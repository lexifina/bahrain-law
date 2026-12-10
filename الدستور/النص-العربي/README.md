# دستور مملكة البحرين: النص العربي

The Constitution of the Kingdom of Bahrain of 14 February 2002 in Arabic, its only official text, as amended in
2012, 2017 and 2018. The text in force since 25 October 2018 is current: no later amendment was found as of
10 December 2026. The English translation is in [`../الترجمة-الإنجليزية/`](../الترجمة-الإنجليزية/).

Each article has its own file (`art-001.md` to `art-125.md`), numbered as in the source. The other files are
`promulgation.md` (the instrument of promulgation of 14 February 2002), `preamble.md` and `signature.md`. Each part,
chapter and section heading has its own file: `part-N.md`, `part-4-chapter-N.md` and
`part-4-chapter-3-section-N.md`.

| In force | Instrument (Official Gazette) | Provisions |
| --- | --- | --- |
| 2002-02-14 | دستور مملكة البحرين (14 February 2002; art. 125: in force on publication) | all |
| 2012-05-03 | تعديلات دستور مملكة البحرين الصادرة سنة 2012 (supplement to issue 3050, 3 May 2012) | 42(c), 46 (new paragraph), 52, 53, 57(a), 59, 65, 67(b)-(d), 68, 83, 85, 86, 88, 91 first paragraph, 92(a), 102, 103, 109(b)-(c), 115, 120(a) |
| 2017-03-30 | تعديل دستور مملكة البحرين الصادر سنة 2017 (supplement to issue 3307, 30 March 2017) | 105(b) |
| 2018-10-25 | تعديل دستور مملكة البحرين الصادر سنة 2018 (issue 3390, 25 October 2018) | 91 |

Each version is one commit, dated on the day it came into force.

## Source

Official texts from the Legislation and Legal Opinion Commission (هيئة التشريع والرأي القانوني), retrieved
2026-12-10:

| Text | URL | sha256 |
| --- | --- | --- |
| consolidated text (page updated 25 April 2025) | <https://www.lloc.gov.bh/page/دستور%20مملكة%20البحرين> | `ae801c77e27135a681141f32c9c27b4bb837132e6e8900f12cdd16420b8edcb7` |
| Constitution as promulgated, 2002 | <https://www.lloc.gov.bh/Legislation/HTM/Constitution> | `8ba5f1b1f7bde19acb2afbf1f0cd881746956bbcd1b5d4c42b25e0001053e0ee` |
| amendments of 2012 | <https://www.lloc.gov.bh/Legislation/HTM/ConstAmend2012> | `bf1b586cd132a676ed7b0363cafe026050f4fd9f3e4d3acddf984bb379d45816` |
| amendment of 2017 | <https://www.lloc.gov.bh/Legislation/HTM/ConstAmend2017> | `447632c02ed1a9fff9ba3a5c3c3aee2d77fb57a5806dcb6d3d6f59637962f73f` |
| amendment of 2018 | <https://www.lloc.gov.bh/Legislation/HTM/ConstAmend2018> | `2f244e17617f8d116bdbdca1e33777cb5d833443e77b638b27cf8ce52bad8fd4` |
| Gazette image, 2012 | <https://www.lloc.gov.bh/PDF/ConstAmend2012.pdf> | `7aaf620f9313840520ad5fc0da2fd5a7a46e50e415c303c05a244b4221278d7b` |
| Gazette image, 2017 | <https://www.lloc.gov.bh/PDF/ConstAmend2017.pdf> | `5c2aebad8422d8de71f99a74cabeba829626e29ac22be150ecf0c1e469a34b60` |
| Gazette image, 2018 | <https://www.lloc.gov.bh/PDF/ConstAmend2018.pdf> | `22f0b737187cf6e011a8e98ba75f0b1ef81d59e55dc3e506e5b178c56c42e013` |

The current text is the consolidated page with whitespace normalised. In three places the page's wording differs
from the instrument that enacted the provision, and the instrument's wording is used:

- art. 16(b): للشروط (page: لشروط);
- art. 45(a): سنه (page: سنة);
- art. 115: الميزانية (page: الميزاينة; the 2012 Gazette image reads الميزانية).

Older versions keep the page's typography wherever the wording is the same. Each article of each version matches,
letter for letter, the Commission's text of the 2002 Constitution with the amendments in force at that date
applied. The one exception is a slip in the 2002 file, art. 54 ويحوز for ويجوز. The Commission's notes under
amended articles are not reproduced, because the commits record the amendments.

Rebuild and check: `python -X utf8 tools/constitution/append.py --repo . --cache <dir> --dry-run`.
