"""The explanatory memoranda of the Constitution of the Kingdom of Bahrain and the National Action Charter.

    python -X utf8 tools/constitution/append.py texts [--src DIR] [--repo .]

Fetches (or reads from DIR, as memo.html and charter.html) the two official pages of the Legislation and Legal
Opinion Commission (هيئة التشريع والرأي القانوني):

    https://www.lloc.gov.bh/page/مذكرة تفسيرية لدستور مملكة البحرين
    https://www.lloc.gov.bh/page/ميثاق العمل الوطني

and writes, from the page's content block (<div class="pagecontent">, up to "آخر تحديث"), one paragraph per <p>,
headings from the LLOCH1/LLOCH3 (##) and LLOCH4 (###) classes:

- الدستور/المذكرة-التفسيرية/2002.md: the explanatory memorandum attached to the Constitution of 14 February 2002,
  which the Constitution's preamble makes the reference for interpreting its provisions;
- الدستور/المذكرة-التفسيرية/2012.md and 2018.md: the memoranda of the 2012 amendments and of the 2018 amendment of
  article 91, which the same page carries after it (the page has none for the 2017 amendment);
- الدستور/ميثاق-العمل-الوطني/text.md: the National Action Charter approved by referendum on 14 February 2001.

The page separates the memoranda with "* * * *" lines, which are not kept. The run checks that every paragraph
written occurs in the page text and prints "N/N match".
"""
import argparse
import html
import os
import re
import sys
import urllib.parse
import urllib.request

PAGES = {"memo": "مذكرة تفسيرية لدستور مملكة البحرين", "charter": "ميثاق العمل الوطني"}
MEMO_DIR = "الدستور/المذكرة-التفسيرية"
CHARTER_DIR = "الدستور/ميثاق-العمل-الوطني"


def page(name, src):
    if src and os.path.exists(os.path.join(src, name + ".html")):
        return open(os.path.join(src, name + ".html"), encoding="utf-8").read()
    url = "https://www.lloc.gov.bh/page/" + urllib.parse.quote(PAGES[name])
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=120).read().decode("utf-8")


def blocks(t):
    a = t.find('<div class="pagecontent">')
    b = t.find("آخر تحديث", a)
    c = t[a:b]
    out = []
    for m in re.finditer(r"<(h1|p)([^>]*)>(.*?)</\1>", c, re.S):
        tag, attrs, inner = m.groups()
        inner = re.sub(r"<br\s*/?>", "\n", inner)
        inner = html.unescape(re.sub(r"<[^>]+>", "", inner))
        lines = [re.sub(r"\s+", " ", x).strip() for x in inner.split("\n")]
        txt = " ".join(x for x in lines if x) if tag == "p" else " — ".join(x for x in lines if x)
        if not txt:
            continue
        cls = re.search(r'class="([^"]*)"', attrs)
        cls = cls.group(1) if cls else ""
        if tag == "h1":
            out.append("# " + txt)
        elif "LLOCH1" in cls or "LLOCH3" in cls:
            out.append("## " + txt)
        elif "LLOCH4" in cls:
            out.append("### " + txt)
        else:
            out.append(txt)
    return out, c


def split_memo(paras):
    parts, cur = [], []
    for p in paras:
        if p.replace(" ", "") == "##****":
            parts.append(cur)
            cur = []
        else:
            cur.append(p)
    parts.append(cur)
    assert len(parts) == 3, len(parts)
    first = parts[0]
    first[0] = first[0].replace("# ", "# ", 1)
    later = [["# " + p[0][3:]] + p[1:] for p in parts[1:]]
    assert "2012" in later[0][0] and "2018" in later[1][0], (later[0][0], later[1][0])
    return {"2002.md": first, "2012.md": later[0], "2018.md": later[1]}


def check(files, raw):
    flat = re.sub(r"\s+", " ", html.unescape(re.sub(r"<br\s*/?>", " ", re.sub(r"<(?!br)[^>]+>", " ", raw))))
    n = ok = 0
    for body in files.values():
        for p in body:
            text = re.sub(r"^#+ ", "", p)
            for piece in text.split(" — "):
                n += 1
                ok += piece in flat
    return ok, n


def main(argv):
    ap = argparse.ArgumentParser(prog="append.py texts")
    ap.add_argument("--src")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--only", choices=["2002", "2012", "2018", "charter"], action="append")
    a = ap.parse_args(argv)
    memo_paras, memo_raw = blocks(page("memo", a.src))
    charter_paras, charter_raw = blocks(page("charter", a.src))
    memo = split_memo(memo_paras)
    want = set(a.only or ["2002", "2012", "2018", "charter"])
    written = {}
    for name, body in memo.items():
        if name[:4] in want:
            written[os.path.join(MEMO_DIR, name)] = body
    if "charter" in want:
        written[os.path.join(CHARTER_DIR, "text.md")] = charter_paras
    for path, body in written.items():
        full = os.path.join(a.repo, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n\n".join(body) + "\n")
    ok1, n1 = check(memo, memo_raw)
    ok2, n2 = check({"c": charter_paras}, charter_raw)
    print("memoranda %d/%d match, charter %d/%d match; wrote %s" % (ok1, n1, ok2, n2, ", ".join(sorted(written))))
    return 0 if ok1 == n1 and ok2 == n2 else 1
