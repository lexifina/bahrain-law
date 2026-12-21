# Bahrain: law history in git

**English** · **[اقرأ بالعربية](README.md)**

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/effort-dark.svg">
<img alt="Bahraini law in this repository: what it holds, changes by the year they took effect, completeness against the official sources, and the correctness of what is held" src="data/effort-light.svg" width="880">
</picture>

The law of Bahrain as a git history: one file per provision, one commit per version on the day it took effect, and the act that made each change as the commit's author. `git blame` names the act behind every article; `git log` lists every change to an article; picking a date gives the text in force that day.

Part of [lexifina/global-law](https://github.com/lexifina/global-law), one git history for every country's law: this is Bahrain's national law, which global-law reads at `bahrain/national/acts/`.

**What is in it now:** Bahrain's legislation in Arabic from the Legislation and Legal Opinion Commission, 1971 to 2026: 542 laws, 799 decree-laws, 823 decrees, 489 royal and amiri orders and 9,298 decisions of the Cabinet, ministers and public bodies, each as issued; 401 legal opinions of the Commission; 82 Constitutional Court judgments, 7,530 Court of Cassation judgments and 24,826 judgments of the courts in commercial disputes (from the Supreme Judicial Council's sites); and the Constitution in Arabic, in 4 versions (2002, 2012, 2017, 2018), with its explanatory memorandum and the National Action Charter, and in the Commission's English translation. Beside them, `legal-system/` holds facts about the state from Wikidata; they are not law. [`STRUCTURE.md`](STRUCTURE.md) sets out the folders; [`REPRODUCE.md`](REPRODUCE.md) says how the first files were made.

Each instrument is one file (`القوانين/<year>/<number>.md`); the Constitution is a folder with one file per provision: `الدستور/الترجمة-الإنجليزية/art-001.md` is Article 1 and `الدستور/الترجمة-الإنجليزية/preamble.md` the preamble.

The legislation is in Arabic, the official text, as the Commission publishes it. The Constitution is here in Arabic (`الدستور/النص-العربي/`), the text that prevails, and in the Commission's unofficial English translation (`الدستور/الترجمة-الإنجليزية/`).

## Questions as git commands

| Question | Command |
| --- | --- |
| Every change to Article 1 of the Constitution | `git log -p --word-diff -- constitution/art-001.md` |
| Which act wrote each line of Article 1? | `git blame constitution/art-001.md` |
| Every version of the Constitution, with the day each took effect | `git log --format="%h %(trailers:key=In-force,valueonly,separator=) %an" -- constitution ":^constitution/README.md"` |
| Article 1 as in force on 1 January 2026 | `python tools/on.py 2026-01-01 constitution art-001` |

**Outside git**, we also host this record publicly, for free:

- **[Ask Claude about Bahraini law](https://global-law.lexifina.com/v1/try_claude?country=bahrain)**: opens Claude with a first question ready.
- **[Ask ChatGPT](https://global-law.lexifina.com/v1/try_chatgpt?country=bahrain)**: the same question in ChatGPT.
- **[Search Bahraini law on our site](https://lexifina.com/law?country=bahrain&q=freedom+of+opinion)**: a search for "freedom of opinion", with each provision's text and its versions, no account needed.
- **[Developer REST API](https://global-law.lexifina.com/v1/search_law?query=freedom+of+opinion&jurisdiction=bahrain)**: the same search as JSON, with no key. See the [documentation here](https://lexifina.com/api/global-law).

Both assistants read the record through the free Global law connector (MCP, `https://global-law.lexifina.com/mcp`); the first time, the chat gives you the link that adds it. Ask in English.

**Host it yourself easily.** All it takes is git and Python, and the tools run on your machine:

```sh
git clone --depth 1 https://github.com/lexifina/global-law && cd global-law
python3 tools/countries.py add bahrain/national/acts
python3 tools/law.py show 2026-01-01 bahrain/national/acts/constitution/art-001.md
```

Opened in Claude Code, Cursor, VS Code or Codex, the clone also starts a local MCP server with the same tools ([MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md)).

## Dates

Each commit is dated at noon, Asia/Bahrain, on the day the version took effect, and carries it in its `In-force:` trailer:

- the Arabic Constitution is dated by the day each text was issued: 14 February 2002, then the amendments of 2012, 2017 and 2018;
- the English translation's one version is dated 25 April 2025, the "Last updated" date of the Commission's page, as the oldest version available. The text is older: notes under 20 of its articles cite the amendments of 2012, 2017 and 2018. A date before 25 April 2025 gives no text;
- the Wikidata facts are dated 14 August 1971, the inception date Wikidata records for the state, and then 30 October 2026, the day they were retrieved, not a day anything was enacted.

The English translation's version, and the first set of facts, are credited to the publisher, the Legislation and Legal Opinion Commission, as the "oldest version available" (`Kind: publisher`); the later facts to "Wikidata facts as retrieved 2026-10-30". The committer is Lexifina.

## How it is checked

- `tools/check_repo.py` reads every version back from git on the day it took effect and on the day before and compares it with the corpus, whose hash is in `data/corpus.sha256`; it also checks that every commit's trailers parse, that `main` has no merge commits and that no commit is dated in the future.
- `tools/build.py` writes the history from that one corpus file, and the same corpus gives the same commit hashes. [`REPRODUCE.md`](REPRODUCE.md) records that the checks were not yet run for this build and that no second build has been compared.
- The sha256 of the page the Constitution was parsed from is in `data/versions.json`. The page's footnote markers are dropped; its amendment notes are kept below a line at the end of the articles they concern.
- [vulnerabilities/](vulnerabilities/): possible drafting mistakes in this law, found by global-law's detectors and checked by hand. Not run yet.

## What it does not show

- **Amendment history of the English translation.** The Commission's English page shows one text, so in English the amendments of 2012, 2017 and 2018 are in it but not as commits of their own (the Arabic Constitution has them as versions).
- **Treaties.** None yet, and no catalogue of treaty actions. They will be added only where Law No. 22 of 2006, Article 4(2), clearly covers them.

## Sources

| Source | Kind | Past versions | Notes |
| --- | --- | --- | --- |
| [Legislation and Legal Opinion Commission](https://www.lloc.gov.bh/en/page/The%20Constitution%20of%20the%20Kingdom%20of%20Bahrain) | Official site: the Constitution as amended, in English | no, one text | Page "Last updated 25-April-2025", read on 30 October 2026; marked an unofficial translation, the Arabic text prevails |
| [Wikidata](https://www.wikidata.org/wiki/Q398) | Facts about the state (CC0), not law | as read | Read on 30 October 2026 |

## Licence

See [`LICENSE`](LICENSE). Legislative Decree (Law) No. 22 of 2006, Article 4(2), excludes statutes and all official documents from copyright protection, while the Commission's site terms reserve rights in its content; the text is published only under the Article 4(2) exemption and will be withdrawn on request. The Wikidata facts are CC0 1.0, and so are Lexifina's history, commit messages, tables and tools.

No AI model wrote, translated or corrected legal text; the scripts were written by an AI model (see [`REPRODUCE.md`](REPRODUCE.md)).

## Visualisations

- [visualisations/](visualisations/): charts drawn from this repository. Not drawn yet.

## More

From [lexifina/global-law](https://github.com/lexifina/global-law):

- [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md): every feature, and what every corpus must support (`git blame`, `law.py`, the MCP tools)
- [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md): questions and answers · [CONTRIBUTING.md](https://github.com/lexifina/global-law/blob/main/CONTRIBUTING.md): proposing changes · [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md): the MCP server · [REPRODUCE.md](https://github.com/lexifina/global-law/blob/main/REPRODUCE.md): how it was built · [CHANGELOG.md](https://github.com/lexifina/global-law/blob/main/CHANGELOG.md)
- [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md): how current each corpus is · [Monitoring](https://github.com/lexifina/global-law/tree/main/monitoring): whether updates are running · [WATCHING.md](https://github.com/lexifina/global-law/blob/main/WATCHING.md): how each official source is watched for changes
- [performance/](https://github.com/lexifina/global-law/tree/main/performance): how fast the tools are, measured
- [visualisations/](https://github.com/lexifina/global-law/tree/main/visualisations): charts and bridges across the world's law
- [Vulnerabilities](https://github.com/lexifina/global-law/tree/main/vulnerabilities): mistakes in legislation as published
