#!/usr/bin/env python3
"""Build the zBitx operating manual (docs/manual/*.html) from Markdown.

The pages are written in docs/manual-src/*.md, in the same Markdown the old
GitHub wiki used, so wiki pages can be copied in as they are. _Sidebar.md sets
the order of the contents menu, and Home.md becomes manual/index.html.

    pip install markdown
    python3 docs/build_manual.py

Run it after editing any page in manual-src, then commit docs/manual.
"""
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
SRC = HERE / "manual-src"
OUT = HERE / "manual"
IMG = OUT / "images"
REPO = HERE.parent
WIKI = "https://github.com/drexjj/zbitx/wiki/"


def slug(text):
    """GitHub-style heading anchor, so old wiki #links keep working."""
    t = html.unescape(re.sub(r"<[^>]+>", "", text)).strip().lower()
    t = t.replace("‑", "-").replace("‐", "-")
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def page_name(stem):
    return "index" if stem == "Home" else stem


def fix_link(target, pages):
    """Rewrite a wiki link target to a manual page, image or external URL."""
    t = target.strip()
    if t.startswith(WIKI):
        t = t[len(WIKI):]
    elif t.rstrip("/") == WIKI.rstrip("/"):
        return "index.html"
    if re.match(r"^[a-z]+:", t) or t.startswith("#") or t.startswith("//"):
        return t
    base, _, anchor = t.partition("#")
    if re.search(r"\.(png|jpe?g|gif|svg|webp)$", base, re.I):
        return "images/" + base.split("/")[-1]
    if base in pages or base == "Home":
        return page_name(base) + ".html" + ("#" + anchor if anchor else "")
    return t


def read_version():
    try:
        for line in (REPO / "release_notes.md").read_text().splitlines():
            m = re.match(r"#\s*(v[\d.]+\w*)", line)
            if m:
                return m.group(1)
    except OSError:
        pass
    return ""


def sidebar(pages, current):
    out, in_list = [], False
    out.append('<p><strong><a href="index.html"%s>Home</a></strong></p>'
               % (' aria-current="page"' if current == "index" else ""))
    for line in (SRC / "_Sidebar.md").read_text().splitlines():
        line = line.strip()
        g = re.match(r"^\*\*(.+)\*\*$", line)
        li = re.match(r"^- \[(.+?)\]\((.+?)\)", line)
        if g:
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append("<p><strong>%s</strong></p>" % html.escape(g.group(1)))
        elif li:
            name, target = li.group(1), li.group(2)
            if target == "Home":
                continue
            if not in_list:
                out.append("<ul>")
                in_list = True
            href = fix_link(target, pages)
            cur = ' aria-current="page"' if href == current + ".html" else ""
            out.append('<li><a href="%s"%s>%s</a></li>' % (href, cur, html.escape(name)))
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · zBitx manual</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#1a1e1d">
<link rel="icon" href="../assets/zbitx-icon-32.png" type="image/png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&amp;family=Space+Grotesk:wght@500;700&amp;display=swap">
<link rel="stylesheet" href="manual.css">
</head>
<body>
<header class="top">
  <details class="side-menu"><summary aria-label="Contents"><span></span><span></span><span></span></summary></details>
  <a class="brand" href="index.html"><img src="../assets/zbitx-icon-64.png" alt="" width="32" height="32"><b>zBitx</b><span>Manual</span></a>
  <div class="search">
    <input id="q" type="search" placeholder="Search the manual" autocomplete="off" aria-label="Search the manual">
    <div id="results" hidden></div>
  </div>
  <a class="out" href="../index.html">zBitx home</a>
</header>
<div class="layout">
  <aside class="side">{side}<p class="ver">{ver}</p></aside>
  <main>
    {toc}<article>{body}</article>
    <footer><p>zBitx custom software by JJ, W9JES, Mike, KB2ML and contributors. Something wrong or out of date? <a href="https://github.com/drexjj/zbitx/issues" target="_blank" rel="noopener">Tell us on GitHub</a> or on <a href="https://discord.gg/tCCjw5g5Pf" target="_blank" rel="noopener">Discord</a>. · <a href="https://github.com/drexjj/zbitx/releases" target="_blank" rel="noopener">Releases</a></p></footer>
  </main>
</div>
<script src="search.js"></script>
<script src="manual.js"></script>
</body>
</html>
"""


def convert(md_text, pages):
    # wiki links and images: [text](Target) / ![alt](file.png)
    md_text = re.sub(r"(!?\[[^\]]*\])\(([^)\s]+)\)",
                     lambda m: m.group(1) + "(" + fix_link(m.group(2), pages) + ")", md_text)
    # task lists
    md_text = re.sub(r"^(\s*)- \[ \] ", r"\1- ☐ ", md_text, flags=re.M)
    md_text = re.sub(r"^(\s*)- \[[xX]\] ", r"\1- ☑ ", md_text, flags=re.M)
    # python-markdown needs a blank line before a list or table that follows a paragraph
    out, fence, prev = [], False, ""
    block = re.compile(r"^\s*(?:[-*+] |\d+\. |\||>|#)")
    for line in md_text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        elif (not fence and re.match(r"^\s*(?:[-*] |\d+\. |\|)", line)
              and prev.strip() and not block.match(prev) and not prev[:1].isspace()):
            out.append("")
        out.append(line)
        prev = line if not fence else ""
    md_text = "\n".join(out)
    body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"],
                             output_format="html5")
    # heading ids and anchor links
    seen = {}

    def head(m):
        level, inner = m.group(1), m.group(2)
        s = slug(inner) or "section"
        n = seen.get(s, 0)
        seen[s] = n + 1
        if n:
            s = "%s-%d" % (s, n)
        return ('<h%s id="%s">%s<a class="hl" href="#%s" aria-label="Link to this section">#</a></h%s>'
                % (level, s, inner, s, level))
    body = re.sub(r"<h([1-4])>(.*?)</h\1>", head, body)
    body = re.sub(r"<table>", '<div class="tw"><table>', body)
    body = body.replace("</table>", "</table></div>")
    body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', body)
    body = body.replace("<img ", '<img loading="lazy" ')
    # GitHub alerts: > [!NOTE], [!TIP], [!IMPORTANT], [!WARNING], [!CAUTION]
    body = re.sub(r"<blockquote>\s*<p>\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*",
                  lambda m: '<blockquote class="alert %s"><p class="alert-t">%s</p><p>'
                  % (m.group(1).lower(), m.group(1).title()), body)
    body = body.replace('<p class="alert-t">Note</p><p></p>', '<p class="alert-t">Note</p>')
    return body


def text_of(fragment):
    t = re.sub(r"<pre>.*?</pre>", lambda m: " " + re.sub(r"<[^>]+>", " ", m.group(0)) + " ", fragment, flags=re.S)
    t = re.sub(r'<a class="hl"[^>]*>#</a>', "", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t).strip()


def main():
    pages = sorted(p.stem for p in SRC.glob("*.md") if not p.stem.startswith("_"))
    ver = read_version()
    if OUT.exists():
        for f in OUT.glob("*.html"):
            f.unlink()
    IMG.mkdir(parents=True, exist_ok=True)
    for f in SRC.iterdir():
        if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"):
            shutil.copy2(f, IMG / f.name)

    index, problems, built = [], [], {}
    for stem in pages:
        md_text = (SRC / (stem + ".md")).read_text()
        body = convert(md_text, pages)
        name = page_name(stem)
        m = re.search(r"<h1[^>]*>(.*?)<a class=\"hl\"", body)
        title = text_of(m.group(1)) if m else stem.replace("-", " ")
        built[name] = body
        h2s = re.findall(r'<h2 id="([^"]+)">(.*?)<a class="hl"', body)
        toc = ""
        if len(h2s) >= 3:
            toc = ('<nav class="toc" aria-label="On this page"><b>On this page</b>'
                   + "".join('<a href="#%s">%s</a>' % (a, text_of(h)) for a, h in h2s) + "</nav>")
        first_p = re.search(r"<p>(.*?)</p>", body, re.S)
        desc = html.escape(text_of(first_p.group(1))[:200] if first_p else title, quote=True)
        (OUT / (name + ".html")).write_text(PAGE.format(
            title=html.escape(title), desc=desc, side=sidebar(pages, name),
            ver=("zBitx software " + ver if ver else ""), toc=toc, body=body))
        # search index: one entry per section
        parts = re.split(r'(?=<h[1-3] id=")', body)
        for part in parts:
            hm = re.match(r'<h[1-3] id="([^"]+)">(.*?)<a class="hl"', part)
            heading = text_of(hm.group(2)) if hm else title
            anchor = hm.group(1) if hm and not part.startswith("<h1") else ""
            x = text_of(part)
            if x:
                index.append({"p": name + ".html", "t": title, "h": heading, "a": anchor, "x": x})

    # check internal links
    ids = {n: set(re.findall(r'id="([^"]+)"', b)) for n, b in built.items()}
    for n, b in built.items():
        for href in re.findall(r'href="([^"]+)"', b):
            if re.match(r"^[a-z]+:", href):
                continue
            page, _, anchor = href.partition("#")
            if page.startswith("images/"):
                if not (IMG / page[7:]).exists():
                    problems.append("%s: missing image %s" % (n, page))
                continue
            target = page[:-5] if page.endswith(".html") else (n if page == "" else None)
            if target is None or target not in built:
                problems.append("%s: link to %s" % (n, href))
            elif anchor and anchor not in ids[target]:
                problems.append("%s: no #%s on %s" % (n, anchor, target))

    (OUT / "search.js").write_text("window.MANUAL_INDEX=" + json.dumps(index, ensure_ascii=False,
                                                                       separators=(",", ":")) + ";\n")
    print("Built %d pages, %d search entries (%s)" % (len(built), len(index), date.today()))
    for p in problems:
        print("  check:", p)
    return 1 if problems and "--strict" in sys.argv else 0


if __name__ == "__main__":
    sys.exit(main())
