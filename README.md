# البحرين: تاريخ القانون في git

**العربية** · **[Read it in English](README.en.md)**

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/effort-dark.svg">
<img alt="القانون البحريني في هذا المستودع: ما يحتويه، والتعديلات بحسب سنة نفاذها، والاكتمال مقارنة بالمصادر الرسمية، وصحة ما يحتويه" src="data/effort-light.svg" width="880">
</picture>

قانون البحرين في صورة تاريخ git: ملف واحد لكل حكم، ورسالة إيداع (commit) واحدة لكل نسخة في يوم نفاذها، والتشريع الذي أحدث كل تغيير مؤلفًا للإيداع. يذكر `git blame` التشريع الذي يقف وراء كل مادة؛ ويعرض `git log` كل تغيير طرأ على مادة؛ واختيار تاريخ يعطي النص النافذ في ذلك اليوم.

جزء من [lexifina/global-law](https://github.com/lexifina/global-law)، تاريخ git واحد لقانون كل دولة: هذا هو القانون الوطني للبحرين، الذي يقرؤه global-law في `bahrain/national/acts/`.

**ما يحتويه الآن:** تشريعات البحرين باللغة العربية من هيئة التشريع والرأي القانوني، من 1971 إلى 2026: 542 قانونًا، و799 مرسومًا بقانون، و823 مرسومًا، و489 أمرًا ملكيًا وأميريًا، و9,298 قرارًا لمجلس الوزراء والوزراء والهيئات العامة، كلٌّ كما صدر؛ و401 رأي قانوني للهيئة؛ و82 حكمًا للمحكمة الدستورية، و7,530 حكمًا لمحكمة التمييز، و24,826 حكمًا للمحاكم في المنازعات التجارية (من مواقع المجلس الأعلى للقضاء)؛ والدستور باللغة العربية في 4 نسخ (2002، 2012، 2017، 2018) مع مذكرته التفسيرية وميثاق العمل الوطني، وفي الترجمة الإنجليزية للهيئة. وإلى جانبها، يحتوي `legal-system/` على حقائق عن الدولة من Wikidata، وهي ليست قانونًا. يبيّن [`STRUCTURE.md`](STRUCTURE.md) المجلدات، ويشرح [`REPRODUCE.md`](REPRODUCE.md) كيف صُنعت الملفات الأولى.

كل أداة تشريعية ملف واحد (`القوانين/<السنة>/<الرقم>.md`)؛ والدستور مجلد بملف واحد لكل حكم: `الدستور/الترجمة-الإنجليزية/art-001.md` هو المادة 1، و`الدستور/الترجمة-الإنجليزية/preamble.md` هو الديباجة.

التشريعات باللغة العربية، وهي النص الرسمي، كما تنشرها الهيئة. والدستور هنا بالعربية (`الدستور/النص-العربي/`)، وهو النص الذي يُعتد به، وفي الترجمة الإنجليزية غير الرسمية للهيئة (`الدستور/الترجمة-الإنجليزية/`).

## الأسئلة في صورة أوامر git

| السؤال | الأمر |
| --- | --- |
| كل تغيير في المادة 1 من الدستور | `git log -p --word-diff -- constitution/art-001.md` |
| أي تشريع كتب كل سطر من المادة 1؟ | `git blame constitution/art-001.md` |
| كل نسخة من الدستور، مع يوم نفاذ كل منها | `git log --format="%h %(trailers:key=In-force,valueonly,separator=) %an" -- constitution ":^constitution/README.md"` |
| المادة 1 كما كانت نافذة في 1 يناير 2026 | `python tools/on.py 2026-01-01 constitution art-001` |

**خارج git** نستضيف هذا السجل أيضًا للعموم، مجانًا:

- **[اسأل Claude عن القانون البحريني](https://global-law.lexifina.com/v1/try_claude?country=bahrain)**: يفتح Claude وفيه سؤال أول جاهز.
- **[اسأل ChatGPT](https://global-law.lexifina.com/v1/try_chatgpt?country=bahrain)**: السؤال نفسه في ChatGPT.
- **[ابحث في القانون البحريني على موقعنا](https://lexifina.com/law?country=bahrain&q=freedom+of+opinion)**: بحث عن "حرية الرأي"، مع نص كل حكم ونسخه، دون حاجة إلى حساب.
- **[واجهة REST للمطورين](https://global-law.lexifina.com/v1/search_law?query=freedom+of+opinion&jurisdiction=bahrain)**: البحث نفسه بصيغة JSON، دون مفتاح. انظر [التوثيق هنا](https://lexifina.com/api/global-law).

يقرأ كلا المساعدَين السجل عبر موصل Global law المجاني (MCP، `https://global-law.lexifina.com/mcp`)؛ وفي المرة الأولى تعطيك المحادثة الرابط الذي يضيفه. اسأل بالإنجليزية.

**استضفه بنفسك بسهولة.** كل ما يلزم هو git وPython، والأدوات تعمل على جهازك:

```sh
git clone --depth 1 https://github.com/lexifina/global-law && cd global-law
python3 tools/countries.py add bahrain/national/acts
python3 tools/law.py show 2026-01-01 bahrain/national/acts/constitution/art-001.md
```

عند فتح النسخة في Claude Code أو Cursor أو VS Code أو Codex، تشغّل أيضًا خادم MCP محليًا بالأدوات نفسها ([MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md)).

## التواريخ

كل إيداع مؤرخ عند الظهر بتوقيت آسيا/البحرين، في يوم نفاذ النسخة، ويحمل ذلك اليوم في ذيل `In-force:`:

- الدستور العربي مؤرخ بيوم صدور كل نص: 14 فبراير 2002، ثم تعديلات 2012 و2017 و2018؛
- النسخة الوحيدة من الترجمة الإنجليزية مؤرخة في 25 أبريل 2025، وهو تاريخ "آخر تحديث" لصفحة الهيئة، بوصفها أقدم نسخة متاحة. والنص أقدم من ذلك: فالملاحظات تحت 20 من مواده تشير إلى تعديلات 2012 و2017 و2018. ولا يعطي أي تاريخ قبل 25 أبريل 2025 نصًا؛
- حقائق Wikidata مؤرخة في 14 أغسطس 1971، وهو تاريخ النشأة الذي يسجله Wikidata للدولة، ثم في 30 أكتوبر 2026، يوم استرجاعها، وليس يومًا صدر فيه أي شيء.

نسخة الترجمة الإنجليزية، والمجموعة الأولى من الحقائق، منسوبة إلى الناشر، هيئة التشريع والرأي القانوني، بوصفها "أقدم نسخة متاحة" (`Kind: publisher`)؛ والحقائق اللاحقة إلى "Wikidata facts as retrieved 2026-10-30". والمودِع (committer) هو Lexifina.

## كيف يُتحقق منه

- يقرأ `tools/check_repo.py` كل نسخة من git في يوم نفاذها وفي اليوم السابق له ويقارنها بالمدوّنة، التي توجد بصمتها في `data/corpus.sha256`؛ ويتحقق أيضًا من أن ذيول كل إيداع تُقرأ، وأن `main` لا يحتوي إيداعات دمج، وأن لا إيداع مؤرخ في المستقبل.
- يكتب `tools/build.py` التاريخ من ملف المدوّنة الواحد هذا، والمدوّنة نفسها تعطي بصمات الإيداع نفسها. ويسجل [`REPRODUCE.md`](REPRODUCE.md) أن عمليات التحقق لم تُشغَّل بعد لهذا البناء وأنه لم تُقارَن أي نسخة بناء ثانية.
- بصمة sha256 للصفحة التي استُخرج منها الدستور موجودة في `data/versions.json`. أُسقطت علامات الحواشي في الصفحة؛ وحُفظت ملاحظات التعديل تحت خط في نهاية المواد التي تخصها.
- [vulnerabilities/](vulnerabilities/): أخطاء صياغة محتملة في هذا القانون، وجدتها كواشف global-law وتُحقِّق منها يدويًا. لم يُشغَّل بعد.

## ما لا يبيّنه

- **تاريخ تعديلات الترجمة الإنجليزية.** تعرض صفحة الهيئة الإنجليزية نصًا واحدًا، فتعديلات 2012 و2017 و2018 موجودة فيه بالإنجليزية ولكن ليس كإيداعات مستقلة (أما الدستور العربي فيحتويها كنسخ).
- **المعاهدات.** لا شيء منها بعد، ولا فهرس لإجراءات المعاهدات. ولن تُضاف إلا حيث تشملها بوضوح المادة 4(2) من القانون رقم 22 لسنة 2006.

## المصادر

| المصدر | النوع | النسخ السابقة | ملاحظات |
| --- | --- | --- | --- |
| [هيئة التشريع والرأي القانوني](https://www.lloc.gov.bh/en/page/The%20Constitution%20of%20the%20Kingdom%20of%20Bahrain) | الموقع الرسمي: الدستور معدلًا، بالإنجليزية | لا، نص واحد | صفحة "آخر تحديث 25-أبريل-2025"، قُرئت في 30 أكتوبر 2026؛ موسومة بأنها ترجمة غير رسمية، والنص العربي هو المعتمد |
| [Wikidata](https://www.wikidata.org/wiki/Q398) | حقائق عن الدولة (CC0)، ليست قانونًا | كما قُرئت | قُرئت في 30 أكتوبر 2026 |

## الترخيص

انظر [`LICENSE`](LICENSE). تستثني المادة 4(2) من المرسوم بقانون رقم 22 لسنة 2006 القوانين وجميع الوثائق الرسمية من حماية حق المؤلف، في حين تحفظ شروط موقع الهيئة الحقوق في محتواه؛ والنص منشور فقط بموجب استثناء المادة 4(2) وسيُسحب عند الطلب. حقائق Wikidata مرخصة بـ CC0 1.0، وكذلك تاريخ Lexifina ورسائل الإيداع والجداول والأدوات.

لم يكتب أي نموذج ذكاء اصطناعي نصًا قانونيًا أو يترجمه أو يصححه؛ أما البرامج النصية فقد كتبها نموذج ذكاء اصطناعي (انظر [`REPRODUCE.md`](REPRODUCE.md)).

## الرسوم البيانية

- [visualisations/](visualisations/): رسوم بيانية مستمدة من هذا المستودع. لم تُرسم بعد.

## المزيد

من [lexifina/global-law](https://github.com/lexifina/global-law):

- [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md): كل ميزة، وما يجب أن تدعمه كل مدوّنة (`git blame`، `law.py`، أدوات MCP)
- [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md): أسئلة وأجوبة · [CONTRIBUTING.md](https://github.com/lexifina/global-law/blob/main/CONTRIBUTING.md): اقتراح التغييرات · [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md): خادم MCP · [REPRODUCE.md](https://github.com/lexifina/global-law/blob/main/REPRODUCE.md): كيف بُني · [CHANGELOG.md](https://github.com/lexifina/global-law/blob/main/CHANGELOG.md)
- [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md): مدى حداثة كل مدوّنة · [Monitoring](https://github.com/lexifina/global-law/tree/main/monitoring): هل التحديثات تعمل · [WATCHING.md](https://github.com/lexifina/global-law/blob/main/WATCHING.md): كيف يُراقَب كل مصدر رسمي بحثًا عن تغييرات
- [performance/](https://github.com/lexifina/global-law/tree/main/performance): سرعة الأدوات، مقيسة
- [visualisations/](https://github.com/lexifina/global-law/tree/main/visualisations): رسوم بيانية وجسور عبر قوانين العالم
- [Vulnerabilities](https://github.com/lexifina/global-law/tree/main/vulnerabilities): أخطاء في التشريعات كما نُشرت
