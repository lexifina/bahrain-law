"""Appends the Arabic text of the Constitution of the Kingdom of Bahrain to bahrain-law (append-only: new commits on
top of main), under الدستور/النص-العربي/.

    python -X utf8 tools/constitution/append.py --repo DIR --cache DIR [--offline] [--dry-run] [--write DIR]
                                                [--readme FILE]

Sources, all published by the Legislation and Legal Opinion Commission (هيئة التشريع والرأي القانوني, lloc.gov.bh):

  page   https://www.lloc.gov.bh/page/دستور مملكة البحرين
         the Commission's consolidated text: the Constitution of 14 February 2002 as amended in 2012, 2017 and 2018,
         with the instrument of promulgation and a note under each amended article
  c2002  https://www.lloc.gov.bh/Legislation/HTM/Constitution  the Constitution as promulgated (no amendments)
  a2012  https://www.lloc.gov.bh/Legislation/HTM/ConstAmend2012  amendments of 2012 (Official Gazette, supplement to
         issue 3050, Thursday 3 May 2012; image: /PDF/ConstAmend2012.pdf)
  a2017  https://www.lloc.gov.bh/Legislation/HTM/ConstAmend2017  amendment of 2017, art. 105(b) (supplement to issue
         3307, Thursday 30 March 2017; image: /PDF/ConstAmend2017.pdf)
  a2018  https://www.lloc.gov.bh/Legislation/HTM/ConstAmend2018  amendment of 2018, art. 91 (issue 3390, Thursday
         25 October 2018; image: /PDF/ConstAmend2018.pdf)

Each amending instrument is in force from its publication in the Official Gazette, the 2002 Constitution likewise
(art. 125). Four commits, oldest first, dated 12:00 Manama time on those days, then one Lexifina commit with
README.md and this script:

  2002-02-14  promulgation.md, preamble.md, the 14 heading files (part-N[-chapter-N[-section-N]].md),
              art-001.md ... art-125.md, signature.md
  2012-05-03  arts 42(c), 52, 53, 57(a), 59, 65, 67(b-d), 68, 83, 85, 86, 88, 91 first paragraph, 92(a), 102, 103,
              109(b, c), 115, 120(a) replaced; a new paragraph added to art. 46
  2017-03-30  art. 105(b) replaced
  2018-10-25  art. 91 replaced

How the versions are built. The 2018 text (in force today) is the consolidated page, whitespace normalised, with the
corrections in CORRECTIONS (letters where the page differs from the instrument that enacted the provision). The 2017
text is that text with art. 91 as the 2012 amendments left it (first paragraph from a2012, the rest from c2002); the
2012 text is the 2017 text with art. 105(b) from c2002; the 2002 text is the 2012 text with the provisions the 2012
amendments touched set back to c2002. A paragraph whose letters equal a paragraph of the newer text keeps that
text's typography, so each commit changes only what its instrument changed; other paragraphs from the Commission's
HTM files are tidied (tatweel, zero-width characters, spacing before punctuation, item labels as "أ - ").

Gates (the script stops if one fails): 125 articles and 14 headings parsed from the page; every unit of the 2018
text equals the page after whitespace normalisation, apart from CORRECTIONS; every article of each version equals,
letter for letter (Arabic letters and digits only), the text its instruments give: c2002 for 2002 (apart from the
c2002 slips in C2002_SLIPS), c2002 with each amendment's provisions substituted for 2012, 2017 and 2018.

--write DIR writes the 2018 files to DIR instead of committing. --dry-run builds and checks without committing.
Without them, the commits are made with git plumbing on top of origin/main (nothing is checked out) and their ids
printed; --readme FILE adds the Lexifina commit with FILE as the folder's README.md and this script. Push the last
one with: git push origin <sha>:refs/heads/main
"""
import argparse
import datetime as dt
import hashlib
import html
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

BASE = 'https://www.lloc.gov.bh'
SOURCES = {
    'page': (BASE + '/page/' + urllib.parse.quote('دستور مملكة البحرين'), 'page.html'),
    'c2002': (BASE + '/Legislation/HTM/Constitution', 'Constitution.html'),
    'a2012': (BASE + '/Legislation/HTM/ConstAmend2012', 'ConstAmend2012.html'),
    'a2017': (BASE + '/Legislation/HTM/ConstAmend2017', 'ConstAmend2017.html'),
    'a2018': (BASE + '/Legislation/HTM/ConstAmend2018', 'ConstAmend2018.html'),
}
PAGE_URL_SHOWN = BASE + '/page/دستور مملكة البحرين'
FOLDER = 'الدستور/النص-العربي'
COMMITTER = ('Lexifina', 'bahrain-law@lexifina.com')

# Letters where the consolidated page differs from the instrument that enacted the provision; the instrument's
# wording is used. (article, page text, instrument text, instrument)
CORRECTIONS = [
    (16, 'وفقا لشروط التي', 'وفقا للشروط التي', 'c2002'),
    (45, 'وألا تقل سنة عن', 'وألا تقل سنه عن', 'c2002'),
    (115, 'مشروع الميزاينة السنوية', 'مشروع الميزانية السنوية', 'a2012'),
]
# Letters where c2002 differs from the page and the page is right (slips in the Commission's HTM file).
C2002_SLIPS = {54: ('ويحوز', 'ويجوز')}

VERSIONS = [
    dict(day='2002-02-14', src='c2002', name='دستور مملكة البحرين', email='constitution@bahrain.invalid',
         subject='دستور مملكة البحرين الصادر في 14 فبراير 2002',
         basis='art. 125: in force from its publication in the Official Gazette, 14 February 2002 ("ينشر هذا الدستور '
               'المعدل في الجريدة الرسمية، ويعمل به من تاريخ نشره"); promulgated at Riffa Palace on 2 Dhu al-Hijjah 1422 '
               '/ 14 February 2002',
         body='The Constitution of the Kingdom of Bahrain as promulgated on 14 February 2002: the instrument of\n'
              'promulgation, the preamble, 125 articles under their part, chapter and section headings, and the\n'
              'signature. Arabic, the only official text. Wording of the Legislation and Legal Opinion Commission\'s\n'
              'text of the Constitution as promulgated; typography as in its consolidated text.'),
    dict(day='2012-05-03', src='a2012', name='تعديلات دستور مملكة البحرين الصادرة سنة 2012',
         email='constamend2012@bahrain.invalid', subject='تعديلات دستور مملكة البحرين الصادرة سنة 2012',
         basis='art. 3: in force from publication in the Official Gazette, supplement to issue 3050, Thursday 3 May '
               '2012 ("تنشر هذه التعديلات الدستورية في الجريدة الرسمية، وي\u064fعمل بها من تاريخ نشرها")',
         body='Replaces art. 42(c), 52, 53, 57(a), 59, 65, 67(b), (c) and (d), 68, 83, 85, 86, 88, the first\n'
              'paragraph of art. 91, 92(a), 102, 103, 109(b) and (c), 115 and 120(a); adds a paragraph to art. 46.\n'
              'Gazette image: https://www.lloc.gov.bh/PDF/ConstAmend2012.pdf'),
    dict(day='2017-03-30', src='a2017', name='تعديل دستور مملكة البحرين الصادر سنة 2017',
         email='constamend2017@bahrain.invalid', subject='تعديل دستور مملكة البحرين الصادر سنة 2017',
         basis='art. 2: in force from publication in the Official Gazette, supplement to issue 3307, Thursday 30 March '
               '2017 ("ي\u064fنشر هذا التعديل الدستوري في الجريدة الرسمية، وي\u064fعمل به من تاريخ نشره"); issued 2 Rajab 1438 / '
               '30 March 2017',
         body='Replaces art. 105(b): the law organises military justice and sets its jurisdiction in the Bahrain\n'
              'Defence Force, the National Guard and the public security forces.\n'
              'Gazette image: https://www.lloc.gov.bh/PDF/ConstAmend2017.pdf'),
    dict(day='2018-10-25', src='a2018', name='تعديل دستور مملكة البحرين الصادر سنة 2018',
         email='constamend2018@bahrain.invalid', subject='تعديل دستور مملكة البحرين الصادر سنة 2018',
         basis='art. 2: in force from publication in the Official Gazette, issue 3390, Thursday 25 October 2018 '
               '("ي\u064fنش\u064eر هذا التعديل الدستوري في الجريدة الرسمية، وي\u064fعمل به من تاريخ نش\u0652ر\u0650ه"); issued 12 Safar 1440 / '
               '21 October 2018',
         body='Replaces art. 91 (written questions to ministers by members of both Councils).\n'
              'Gazette image: https://www.lloc.gov.bh/PDF/ConstAmend2018.pdf'),
]

ZW = re.compile('[\u200b-\u200f\u202a-\u202e\ufeff]')
LETTERS = re.compile('[^\u0621-\u063a\u0641-\u064a0-9\u0660-\u0669]')
ART_MARK = re.compile(r'^مادة\s*[-\u2013(]?\s*(\d+)\s*[-\u2013)]?$')
LABEL = re.compile(r'^\(?([\u0621-\u064a]{1,2}\u0640?)\)?\s*[-\u2013)]\s*')


# ---------------------------------------------------------------- sources

def fetch(cache: Path, key: str, offline: bool) -> str:
    url, name = SOURCES[key]
    p = cache / name
    if not offline:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=60) as r:
            p.write_bytes(r.read())
    return p.read_text(encoding='utf-8')


def text_of(frag: str) -> str:
    frag = re.sub(r'<br\s*/?>', '\n', frag)
    t = ZW.sub('', html.unescape(re.sub(r'<[^>]+>', '', frag))).replace('\u2003', ' ').replace('\xa0', ' ')
    return '\n'.join(re.sub(r'\s+', ' ', x).strip() for x in t.split('\n')).strip()


def lines(frag: str) -> list:
    return [x for x in text_of(frag).split('\n') if x]


def letters(s) -> str:
    if isinstance(s, list):
        s = ' '.join(s)
    return LETTERS.sub('', s.replace('\u0640', ''))


def label(p: str) -> str:
    """The item letter a paragraph starts with ('' if none)."""
    m = LABEL.match(tidy(p))
    return m.group(1).rstrip('\u0640') if m else ''


def tidy(s: str) -> str:
    """A paragraph from the Commission's Word-made HTM files in the consolidated page's typography."""
    s = ZW.sub('', s)
    s = re.sub('(?<!ه)\u0640+', '', s)
    s = re.sub('\u0640+', '\u0640', s)
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'\s+([،؛:.)])', r'\1', s)
    s = re.sub(r'\(\s+', '(', s)
    return LABEL.sub(lambda m: m.group(1) + ' - ', s, count=1)


def parse_page(h: str) -> dict:
    """The consolidated page -> {unit: [paragraphs]} in order, plus each article's notes (key 'notes')."""
    seg = h[h.find('<h1'):h.find('آخر تحديث')]
    seg = seg[seg.find('</h1>') + 5:]
    units, notes, parts = {}, {}, []
    front = []
    tok = re.compile(r'(?s)<article>(.*?)</article>|<p( class="[^"]*")?>(.*?)</p>')
    for m in tok.finditer(seg):
        if m.group(1) is not None:
            body = m.group(1)
            n = int(re.search(r'مادة \((\d+)\)', text_of(re.search(r'(?s)<header>(.*?)</header>', body).group(1))).group(1))
            sec = re.search(r'(?s)<section[^>]*>(.*?)</section>', body).group(1)
            foot = re.search(r'(?s)<footer>(.*?)</footer>', sec)
            if foot:
                notes[n] = [x for x in lines(foot.group(1)) if not re.fullmatch(r'_+', x)]
                sec = sec[:foot.start()]
            units[f'art-{n:03d}'] = [x for p in re.findall(r'(?s)<p[^>]*>(.*?)</p>', sec) for x in lines(p)]
            parts.append(('art', n))
        else:
            cls, t = (m.group(2) or ''), [x for x in lines(m.group(3)) if x != '* * * *']
            if not t:
                continue
            if 'LLOCH' in cls and t[0].split(' ')[0] in ('الباب', 'الفصل', 'الفرع'):
                parts.append(('head', t))
            elif parts and cls.strip() == 'class="lleft lbold"':
                units['signature'] = t
            elif parts:
                raise SystemExit(f'page: unexpected paragraph after the first heading: {t}')
            else:
                front.append((cls, t))
    # front: the instrument of promulgation, then (from the page-break) the Constitution's own opening and preamble
    k = next(i for i, (c, t) in enumerate(front) if 'pagebreak' in c)
    units = {'promulgation': [x for c, t in front[:k] for x in t],
             'preamble': [x for c, t in front[k:] for x in t], **units}
    # headings -> part-N[-chapter-N[-section-N]]
    ords = {'الأول': 1, 'الثاني': 2, 'الثالث': 3, 'الرابع': 4, 'الخامس': 5, 'السادس': 6}
    out, part, chap, order = {}, 0, 0, []
    for kind, v in parts:
        if kind == 'art':
            order.append(f'art-{v:03d}')
            continue
        word, num = v[0].split(' ', 1)
        if word == 'الباب':
            part, chap, key = ords[num], 0, f'part-{ords[num]}'
        elif word == 'الفصل':
            chap, key = ords[num], f'part-{part}-chapter-{ords[num]}'
        elif word == 'الفرع':
            key = f'part-{part}-chapter-{chap}-section-{ords[num]}'
        else:
            raise SystemExit(f'unknown heading {v}')
        out[key] = v
        order.append(key)
    res = {'promulgation': units['promulgation'], 'preamble': units['preamble']}
    for key in order:
        res[key] = out[key] if key in out else units[key]
    res['signature'] = units['signature']
    return res, notes


def blocks_htm(h: str) -> list:
    h = re.sub(r'(?s)<script.*?</script>|<style.*?</style>|<!--.*?-->', '', h)
    b = h[h.find('<body'):]
    out = []
    for m in re.finditer(r'(?s)<(p|h[1-6])\b[^>]*>(.*?)</\1>', b):
        t = ZW.sub('', text_of(m.group(2)).replace('\n', ' ')).strip()
        if t:
            out.append(t)
    return out


def parse_2002(h: str, headings: set) -> dict:
    arts, cur = {}, None
    for t in blocks_htm(h):
        m = ART_MARK.match(t)
        if m:
            cur = int(m.group(1))
            arts[cur] = []
        elif cur is not None:
            arts[cur].append(t)
    for n, ps in arts.items():  # headings and the signature follow the article before them
        while ps and (letters(ps[-1]) in headings or not letters(ps[-1])):
            ps.pop()
    return arts


def parse_amend(h: str) -> dict:
    """Amending instrument -> {article: (scope, [paragraphs])} of the text it enacts."""
    out, cur = {}, None
    for t in blocks_htm(h):
        if re.match(r'^المادة (الثانية|الثالثة)$', t) or t.startswith('ملك مملكة البحرين'):
            cur = None
            if t.startswith('ملك'):
                break
            continue
        m = re.match(r'^مادة\s*\((\d+)\)\s*(.*?):?$', t)
        whole = re.match(r'^ي\u064f?ستبد\u064e?ل بنص المادة \((\d+)\) من الدستور، النص الآتي:$', t)
        if (m and len(t) < 40) or whole:
            cur = int((m or whole).group(1))
            out[cur] = ((m.group(2).strip(' :') if m else ''), [])
        elif cur is not None:
            out[cur][1].append(t.strip('"“”').strip())
    return out


# ---------------------------------------------------------------- versions

def keep_typography(paras: list, newer: list) -> list:
    """paras (from an HTM file) in the typography of the newer text wherever the letters are the same."""
    by = {letters(p): p for p in newer}
    return [by.get(letters(p)) or tidy(p) for p in paras]


def build(src: dict):
    page, notes = parse_page(src['page'])
    arts = [k for k in page if k.startswith('art-')]
    heads = [k for k in page if k.startswith('part-')]
    assert arts == [f'art-{n:03d}' for n in range(1, 126)], 'page: 125 articles in order'
    assert len(heads) == 14, f'page: 14 headings, got {len(heads)}'
    headings = {letters(x) for k in heads for x in page[k]} | {letters('حمد بن عيسى آل خليفة')}
    c02 = parse_2002(src['c2002'], headings)
    assert sorted(c02) == list(range(1, 126)), 'c2002: 125 articles'
    for n, (old, new) in C2002_SLIPS.items():
        hits = [i for i, p in enumerate(c02[n]) if old in p]
        assert len(hits) == 1, (n, old)
        c02[n][hits[0]] = c02[n][hits[0]].replace(old, new)
    a12, a17, a18 = (parse_amend(src[k]) for k in ('a2012', 'a2017', 'a2018'))
    assert sorted(a12) == [42, 46, 52, 53, 57, 59, 65, 67, 68, 83, 85, 86, 88, 91, 92, 102, 103, 109, 115, 120], sorted(a12)
    assert sorted(a17) == [105] and sorted(a18) == [91]

    v18 = {k: list(v) for k, v in page.items()}
    fixed = []
    for n, old, new, _ in CORRECTIONS:
        k = f'art-{n:03d}'
        hits = [i for i, p in enumerate(v18[k]) if old in p]
        assert len(hits) == 1, (k, old)
        v18[k][hits[0]] = v18[k][hits[0]].replace(old, new)
        fixed.append(k)

    v17 = dict(v18)
    v17['art-091'] = keep_typography(a12[91][1] + c02[91][1:], v18['art-091'])
    v12 = dict(v17)
    v12['art-105'] = keep_typography(c02[105], v18['art-105'])
    v02 = dict(v12)
    for n in a12:
        k = f'art-{n:03d}'
        v02[k] = keep_typography(c02[n], v12[k])
    versions = {'2002-02-14': v02, '2012-05-03': v12, '2017-03-30': v17, '2018-10-25': v18}

    # gates ------------------------------------------------------------
    report = []
    ok = sum(1 for k in page if v18[k] == page[k])
    assert ok == len(page) - len(set(fixed)), 'today: page text apart from CORRECTIONS'
    report.append(f'today = page: {ok}/{len(page)} units identical, {len(set(fixed))} corrected ({", ".join(fixed)})')

    def substitute(n, base, amend):
        """letters of base (2002 paragraphs) with the amendment's paragraphs put in place of those they replace."""
        scope, new = amend
        ps = list(base)
        if 'فقرة جديدة' in scope:
            return ps + new
        if 'الفقرة الأولى' in scope:
            return new + ps[1:]
        if not scope:
            return list(new)
        labs = re.findall(r'[\u0621-\u064a]', re.sub(r'^البن(?:ود|دان|د)', '', scope))
        for p in new:
            lab = LABEL.match(tidy(p))
            if not lab and len(labs) == 1:  # the new text of the one item named (art. 105(b) in 2017)
                p, lab = f'{labs[0]} - {p}', labs[0]
            elif not lab:  # an unlabelled lead-in the amendment repeats (art. 57)
                i = next(i for i, q in enumerate(ps) if letters(q) == letters(p))
                ps[i] = p
                continue
            i = next(i for i, q in enumerate(ps) if label(q) == label(p))
            assert label(p) in labs, (n, scope, label(p))
            ps[i] = p
        return ps

    exp = {}
    for n in range(1, 126):
        exp[(n, '2002-02-14')] = letters(c02[n])
        s12 = substitute(n, c02[n], a12[n]) if n in a12 else list(c02[n])
        exp[(n, '2012-05-03')] = letters(s12)
        s17 = substitute(n, s12, a17[n]) if n in a17 else s12
        exp[(n, '2017-03-30')] = letters(s17)
        exp[(n, '2018-10-25')] = letters(a18[n][1]) if n in a18 else letters(s17)
    for day, v in versions.items():
        bad = [n for n in range(1, 126) if letters(v[f'art-{n:03d}']) != exp[(n, day)]]
        assert not bad, f'{day}: letters differ from the instruments in arts {bad}'
        report.append(f'{day}: 125/125 articles equal the instruments letter for letter')
    # notes on the page name exactly the amended articles
    noted = sorted({int(x) for ns in notes.values() for t in ns for x in re.findall(r'\b\d{1,3}\b', t)})
    assert noted == sorted(set(a12) | {105}), noted
    report.append(f'page notes: {len(noted)} amended articles, all accounted for')
    changed = {}
    days = list(versions)
    for a, b in zip(days, days[1:]):
        changed[b] = [k for k in versions[b] if versions[b][k] != versions[a][k]]
    return versions, changed, report, page


# ---------------------------------------------------------------- files and commits

def render(key: str, paras: list) -> str:
    if key.startswith('art-'):
        title = f'مادة ({int(key[4:])})'
    elif key.startswith('part-'):
        title, paras = paras[0], paras[1:]
    else:
        title = {'promulgation': 'وثيقة إصدار دستور مملكة البحرين', 'preamble': 'الديباجة',
                 'signature': 'التوقيع'}[key]
    return f'# {title}\n\n' + '\n\n'.join(paras) + '\n'


def git(repo, *args, inp=None, env=None):
    r = subprocess.run(['git', '-c', 'core.quotepath=off', '-C', str(repo), *args], input=inp, capture_output=True,
                       env={**os.environ, **(env or {})})
    if r.returncode:
        raise SystemExit(f'git {args[0]}: {r.stderr.decode("utf-8", "replace")}')
    return r.stdout


def blob(repo, data: bytes) -> str:
    return git(repo, 'hash-object', '-w', '--stdin', inp=data).decode().strip()


def mktree(repo, entries: dict) -> str:
    """entries: {name: (mode, type, sha)}"""
    inp = b''.join(f'{m} {t} {s}\t{n}'.encode('utf-8') + b'\0' for n, (m, t, s) in sorted(entries.items()))
    return git(repo, 'mktree', '-z', '--missing', inp=inp).decode().strip()


def ls_tree(repo, spec: str) -> dict:
    out = {}
    try:
        raw = git(repo, 'ls-tree', '-z', spec)
    except SystemExit:
        return out
    for rec in raw.split(b'\0'):
        if rec:
            meta, name = rec.split(b'\t', 1)
            m, t, s = meta.decode().split()
            out[name.decode('utf-8')] = (m, t, s)
    return out


def put(repo, root: str, path: str, sha: str) -> str:
    """The tree root (a tree-ish) with the folder at path set to the tree sha; only the trees on the path are made."""
    parts = path.split('/')

    def rec(spec, i):
        ents = ls_tree(repo, spec) if spec else {}
        if i == len(parts) - 1:
            ents[parts[i]] = ('040000', 'tree', sha)
        else:
            sub = ents.get(parts[i])
            ents[parts[i]] = ('040000', 'tree', rec(sub[2] if sub else None, i + 1))
        return mktree(repo, ents)
    return rec(root, 0)


def commit(repo, tree, parent, msg, author, adate, cdate) -> str:
    env = {'GIT_AUTHOR_NAME': author[0], 'GIT_AUTHOR_EMAIL': author[1], 'GIT_AUTHOR_DATE': adate,
           'GIT_COMMITTER_NAME': COMMITTER[0], 'GIT_COMMITTER_EMAIL': COMMITTER[1], 'GIT_COMMITTER_DATE': cdate}
    return git(repo, '-c', f'user.name={COMMITTER[0]}', '-c', f'user.email={COMMITTER[1]}', 'commit-tree', tree,
               '-p', parent, inp=msg.encode('utf-8'), env=env).decode().strip()


def folder_tree(repo, files: dict) -> str:
    return mktree(repo, {f'{k}.md' if not k.endswith('.md') else k: ('100644', 'blob', blob(repo, v.encode('utf-8')))
                         for k, v in files.items()})


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'texts':
        # The explanatory memoranda and the National Action Charter: see memorandum_charter.py.
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import memorandum_charter
        sys.exit(memorandum_charter.main(sys.argv[2:]))
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', type=Path)
    ap.add_argument('--cache', type=Path, required=True)
    ap.add_argument('--offline', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--write', type=Path)
    ap.add_argument('--readme', type=Path, help='README.md for the folder (added in the last commit)')
    a = ap.parse_args()
    a.cache.mkdir(parents=True, exist_ok=True)
    src = {k: fetch(a.cache, k, a.offline) for k in SOURCES}
    versions, changed, report, page = build(src)
    for line in report:
        print(line)
    for day, ks in changed.items():
        print(f'{day}: {len(ks)} files change: {" ".join(ks)}')
    for k in SOURCES:
        print(f'sha256 {SOURCES[k][1]} {hashlib.sha256((a.cache / SOURCES[k][1]).read_bytes()).hexdigest()}')
    today = versions['2018-10-25']
    if a.write:
        a.write.mkdir(parents=True, exist_ok=True)
        for k, v in today.items():
            (a.write / f'{k}.md').write_text(render(k, v), encoding='utf-8', newline='\n')
        return
    if a.dry_run:
        return
    repo = a.repo
    parent = git(repo, 'rev-parse', 'origin/main').decode().strip()
    pdate = int(git(repo, 'log', '-1', '--format=%ct', parent).decode())
    now = max(int(dt.datetime.now(dt.timezone.utc).timestamp()), pdate)
    for i, v in enumerate(VERSIONS):
        files = {k: render(k, p) for k, p in versions[v['day']].items()}
        tree = put(repo, f'{parent}^{{tree}}', FOLDER, folder_tree(repo, files))
        n = len(changed.get(v['day'], files))
        msg = (f"{v['subject']}\n\n{v['body']}\n\nKind: constitution\nIn-force: {v['day']}\n"
               f"In-force-basis: {v['basis']}\nSource: {SOURCES[v['src']][0] if v['src'] != 'page' else PAGE_URL_SHOWN}\n")
        if v['src'] != 'c2002':
            msg += f'Consolidated: {PAGE_URL_SHOWN}\n'
        parent = commit(repo, tree, parent, msg, (v['name'], v['email']), f"{v['day']}T12:00:00+03:00",
                        f'{now + i} +0000')
        print(v['day'], parent, f'{n} files')
    if a.readme:
        files = {k: render(k, p) for k, p in today.items()}
        files['README.md'] = a.readme.read_text(encoding='utf-8')
        tree = put(repo, f'{parent}^{{tree}}', FOLDER, folder_tree(repo, files))
        tools = mktree(repo, {'append.py': ('100644', 'blob', blob(repo, Path(__file__).read_bytes()))})
        tree = put(repo, tree, 'tools/constitution', tools)
        msg = ('Constitution, Arabic text: README and tools/constitution/append.py\n\n'
               'append.py fetches the Commission\'s texts, checks them and recreates the four commits before this one.\n\n'
               'Kind: documentation\n')
        t = f'{now + len(VERSIONS)} +0000'
        parent = commit(repo, tree, parent, msg, COMMITTER, t, t)
        print('tool', parent)


if __name__ == '__main__':
    main()
