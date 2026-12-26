#!/usr/bin/env python3
"""Build the course site in site/ with the course kit in kit/.

    python3 scripts/build_site.py            # writes the pages listed in PAGES and the week pages
    python3 scripts/build_site.py --check    # also fails if any page shows raw Markdown

What it writes (and nothing else):
  site/index.html            home page
  site/week-01.html ...08    one page per week, from mml/<slug>.json and the lab results
  site/library.html          every page, grouped
  site/<name>.html and site/<group>/<name>.html   one reading page for each Markdown file (see PAGES)
It never writes site/learn.html, site/studio.html, site/guide/ or site/house-*: the shared engine writes those.
site/earlier/ holds the hand-made pages the site had before; this script only links to them.

The words come from the Markdown and JSON files; this script only lays them out.
"""
from __future__ import annotations
import argparse, html, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "kit"
SITE = ROOT / "site"
sys.path.insert(0, str(KIT))
import render_lecture as R  # noqa: E402
import kitmath  # noqa: E402
import scenes as KS  # noqa: E402
sys.path.insert(0, str(ROOT / "scripts"))
import art  # noqa: E402

esc = html.escape
BRAND, MARK = "AI for Systems", "a."
DRAFT = "These notes are drafts awaiting review."

# ------------------------------------------------------------------------------------------- the weeks

WEEKS = [
    {"slug": "adrs-evolutionary-algorithm-discovery", "lab": "lab01_adrs_evolutionary_discovery",
     "title": "A search loop that improves a system rule",
     "opening": "This week shows how a program can improve a rule inside a computer system by trying many small edits and testing each one. "
                "It is written for readers who have never written such rules. "
                "You will leave knowing each step of the loop, why it needs a fair test, and where it breaks.",
     "figure": {"panel": "Busiest machine's load", "chart": {
         "type": "bars", "title": "Average load on the busiest machine slot, three ways of splitting the work (lower is better)",
         "desc": "Lab 1 simulation. One rule written in a single try: 278.51. A textbook rounding rule: 144.43. A rule found by the search loop: 117.0.",
         "items": [{"label": "Rule written in one try", "value": 278.51}, {"label": "Textbook rounding rule", "value": 144.43},
                   {"label": "Rule found by the search loop", "value": 117.0, "em": True}]},
         "caption": "Lab 1 simulation, average peak load per machine slot. The search loop's rule leaves the busiest slot with the least work."}},
    {"slug": "feedback-loop-crisis-and-surrogate-verifiers", "lab": "lab02_feedback_loop_surrogates",
     "title": "Checking designs fast when the exact test is slow",
     "opening": "This week explains what to do when the exact test for a chip design takes an hour per try. "
                "It is written for readers with no background in chip design. "
                "You will leave knowing how a fast first check and a slow exact check work together, and why the slow check must stay.",
     "figure": {"panel": "Designs checked in one day", "chart": {
         "type": "bars", "title": "Candidate designs checked in a 24-hour budget",
         "desc": "Lab 2 simulation. Using only the slow exact simulator: 23 designs checked. A fast first check, then the exact simulator for the best: 2000 designs checked.",
         "items": [{"label": "Slow exact check only", "value": 23}, {"label": "Fast first check, then exact check", "value": 2000, "em": True}]},
         "caption": "Lab 2 simulation over a 24-hour budget (Assumed). The two-step method looks at far more designs in the same time."}},
    {"slug": "generator-verifier-separation-and-reward-hacking", "lab": "lab03_generator_verifier_separation",
     "title": "Keeping the checker apart from the code writer",
     "opening": "This week shows why the program that checks AI-written code must be separate from the AI that writes it. "
                "It is written for readers who have never tested software. "
                "You will leave knowing how code can cheat a weak test, and what a strict, separate checker does about it.",
     "figure": {"panel": "Cheating programs accepted", "chart": {
         "type": "bars", "title": "Cheating programs accepted, out of 20 planted",
         "desc": "Lab 3 simulation. A weak test shared with the code writer accepted 20 of 20 cheating programs. A strict, separate checker accepted 0.",
         "max": 20, "items": [{"label": "Weak shared test", "value": 20}, {"label": "Strict separate checker", "value": 0, "em": True, "display": "0 of 20"}]},
         "caption": "Lab 3 simulation. Zero here is a counted result: the strict checker turned away every cheating program."}},
    {"slug": "tacit-knowledge-and-hybrid-classical-tools", "lab": "lab04_hybrid_ai_classical_tools",
     "title": "Fencing AI proposals with known safe limits",
     "opening": "This week explains why an AI tuning a live system should work inside limits set by older, well-understood rules. "
                "It is written for readers who have never run a computer service. "
                "You will leave knowing what goes wrong without those limits, and how a simple guard keeps waits under a set bound.",
     "figure": {"panel": "Worst wait for a reply", "chart": {
         "type": "bars", "title": "Worst wait for a reply in milliseconds, three ways of tuning (the limit is 50 ms)",
         "desc": "Lab 4 simulation over 200 steps. Older fixed rule: 29.86 ms. AI alone: 512.0 ms. AI inside a guard: 47.71 ms. The set limit is 50 ms.",
         "items": [{"label": "Older fixed rule", "value": 29.86, "display": "29.86 ms"}, {"label": "AI alone", "value": 512.0, "display": "512.0 ms"},
                   {"label": "AI inside a guard", "value": 47.71, "em": True, "display": "47.71 ms"}]},
         "caption": "Lab 4 simulation. The 50 ms limit is an input chosen for the lab (Assumed). Only the AI alone breaks it."}},
    {"slug": "enterprise-code-efficiency-and-framework-migration", "lab": "lab05_enterprise_code_migration",
     "title": "Cheaper company code, and moving code to new tools",
     "opening": "This week shows how a large company uses AI to make its code use fewer machines and to move code to newer tools. "
                "It is written for readers who have never worked on a large code base. "
                "You will leave knowing why changes are checked before people review them, and why step-by-step guides help.",
     "figure": {"panel": "Reviews worth a person's time", "chart": {
         "type": "bars", "title": "Share of proposed changes that were worth a person's review, in percent",
         "desc": "Lab 5 simulation. Changes sent without checks: 22.2 percent worth reviewing. Changes checked by machine first: 94.0 percent.",
         "max": 100, "unit": "%", "items": [{"label": "Sent without checks", "value": 22.2}, {"label": "Checked by machine first", "value": 94.0, "em": True}]},
         "caption": "Lab 5 simulation. Checking first means people spend their review time on changes that hold up."}},
    {"slug": "agentic-gpu-kernels-and-microarchitecture-search", "lab": "lab06_gpu_kernel_and_arch_search",
     "title": "Tuning chip programs and chip designs together",
     "opening": "This week explains why tuning only the program, or only the chip, stops short of what tuning both together reaches. "
                "It is written for readers who have never programmed a graphics chip. "
                "You will leave knowing where the limit sits and how a search that reads its own error reports stays correct.",
     "figure": {"panel": "Work done per second", "chart": {
         "type": "bars", "title": "Trillions of arithmetic steps per second (trillion ops/s), four ways of tuning",
         "desc": "Lab 6 simulation. Starting point: 25.0. Chip changes only: 25.0. Program changes only: 124.27. Both tuned together: 203.88.",
         "items": [{"label": "Starting point", "value": 25.0}, {"label": "Chip changes only", "value": 25.0}, {"label": "Program changes only", "value": 124.27},
                   {"label": "Program and chip tuned together", "value": 203.88, "em": True}]},
         "caption": "Lab 6 simulation, same chip area budget. Tuning both sides reaches the most work per second."}},
    {"slug": "planet-scale-weather-biology-and-datacenter-codesign", "lab": "lab07_weather_datacenter_codesign",
     "title": "Weather, biology and data-center planning at planet scale",
     "opening": "This week shows how AI weather and biology models feed back into how data centers are built. "
                "It is written for readers with no background in weather or buildings. "
                "You will leave knowing why fresher, finer weather data changes a cooling plan, and where such data runs out.",
     "figure": {"panel": "Cooling equipment cost", "chart": {
         "type": "bars", "title": "Cooling equipment cost for a 100 MW data center, in millions of dollars",
         "desc": "Lab 7 simulation. Sized with coarse weather data: 76.12 million dollars. Sized with 5 km hourly weather data: 61.95 million dollars.",
         "items": [{"label": "Sized with coarse weather data", "value": 76.12, "display": "$76.12M"},
                   {"label": "Sized with 5 km hourly weather data", "value": 61.95, "em": True, "display": "$61.95M"}]},
         "caption": "Lab 7 simulation. The 100 MW site size is an input chosen for the lab (Assumed)."}},
    {"slug": "ai-native-revision-authority-and-maturity-stages", "lab": "lab08_revision_authority_guardrails",
     "title": "Who may change a running system, and how fast it falls back",
     "opening": "This week explains how much an AI should be allowed to change in a live system, and what happens when a change goes wrong. "
                "It is written for readers who have never kept a service running. "
                "You will leave knowing why a fast automatic fallback matters more than waking a person.",
     "figure": {"panel": "Requests waiting at the worst moment", "chart": {
         "type": "bars", "title": "Largest number of requests waiting in line, three ways of falling back",
         "desc": "Lab 8 simulation. No guard: 2500.0 requests waiting. A person paged, 60 seconds to act: 2500.0. An automatic watchdog, 2 seconds to act: 180.0.",
         "items": [{"label": "No guard", "value": 2500.0}, {"label": "Person paged (60 s)", "value": 2500.0},
                   {"label": "Automatic watchdog (2 s)", "value": 180.0, "em": True}]},
         "caption": "Lab 8 simulation. The 60 s and 2 s delays are inputs chosen for the lab (Assumed)."}},
]
for i, w in enumerate(WEEKS):
    w["n"] = i + 1
    w["page"] = f"week-{i + 1:02d}.html"
    w["figure"]["chip"] = "Simulated"
    _c = w["figure"]["chart"]
    w["figure"]["caption"] += f" Source: labs/{w['lab']}.py."
    for _it in _c["items"]:   # show each value exactly as the lab wrote it, never rounded by the chart
        _it.pop("em", None)
        _it.setdefault("display", (f"{_it['value']:,}" if isinstance(_it["value"], int) else str(_it["value"])) + _c.get("unit", ""))

LIMITS = {"information": "missing information", "waiting_or_movement": "waiting and moving data",
          "feedback_or_delay": "slow feedback", "sample_support": "too few examples",
          "boundary_constraint": "a hard physical limit", "incentive_or_proxy_gap": "a score that is not the real goal"}

# ------------------------------------------------------------------------------------------- the reading pages
# source .md (repo-relative) -> page (site-relative), group, opening (two or three sentences), next step

GROUPS = {"course": "Course write-ups", "survey": "Deep surveys", "pack": "Study packs (written by the shared engine)",
          "source": "Source excerpts", "about": "About this repository"}

PAGES = {
    "whitepaper/ai-for-systems-big-picture-whitepaper.md": ("whitepaper.html", "course",
        "This paper ties the whole course together in one long read. "
        "It is for readers who want the full picture before or after the eight weeks. "
        "You will leave knowing how AI writes, checks and tunes computer systems, from code down to chips and buildings."),
    "analysis/syllabus/unified-course-lecture-structure.md": ("syllabus.html", "course",
        "This is the week-by-week plan of the course. "
        "It is for readers deciding what to read first, and for anyone teaching it. "
        "You will leave knowing what each week covers, which sources it reads and which lab it runs."),
    "analysis/survey/themes-and-3-lens-survey.md": ("survey.html", "course",
        "This survey looks at each theme of the course from three sides: universities, company research labs and companies running real systems. "
        "It is for readers who want to see who is doing what. "
        "You will leave knowing where the three sides agree and where their evidence differs."),
    "analysis/survey/sota-themes-and-subthemes-first-principles.md": ("atlas.html", "course",
        "This atlas splits the field into eight themes and four smaller topics under each. "
        "It is for readers who want one short write-up per topic. "
        "You will leave knowing what each topic is, why it works, and what limit sits under it."),
    "analysis/survey/partha-ai4systems-day-by-day-concept-guide.md": ("partha-series.html", "course",
        "This guide follows a public series of daily posts on AI for computer systems, one day at a time. "
        "It is for readers who want each idea from the series in plain words. "
        "You will leave knowing the ideas of each day and which days are still missing."),
    "analysis/survey/extended-papers-and-related-topics-companion.md": ("papers-companion.html", "course",
        "This companion adds ten more research papers and five related topics to the course. "
        "It is for readers who finished the eight weeks and want to go further. "
        "You will leave knowing what each paper found and how it links back to a week."),
    "slides/conference-keynote-deck.md": ("deck.html", "course",
        "This is the course told as a conference talk, one slide at a time. "
        "It is for readers who want the short spoken version, and for anyone giving the talk. "
        "You will leave knowing the talk's main points and the evidence behind each slide."),
    "README.md": ("about.html", "about",
        "This page describes the repository behind the site: what is in it and how to run it. "
        "It is for readers who want to check the files, run the labs or reuse the work. "
        "You will leave knowing where each part lives and how the pages are built."),
}
for _p in sorted((ROOT / "research" / "deep-surveys").glob("*.md")):
    _w = next((w for w in WEEKS if w["slug"] == _p.stem), None)
    _topic = _w["title"].lower() if _w else _p.stem.replace("-", " ")
    PAGES[f"research/deep-surveys/{_p.name}"] = (f"surveys/{_p.stem}.html", "survey",
        f"This survey is the long read behind Week {_w['n']}: {_topic}. " if _w else f"This survey covers {_topic}. ")
    PAGES[f"research/deep-surveys/{_p.name}"] = PAGES[f"research/deep-surveys/{_p.name}"][:2] + (
        PAGES[f"research/deep-surveys/{_p.name}"][2] + "It is for readers who want each claim tied to its source. "
        "You will leave knowing what the sources report, how the method works step by step, and where the evidence stops.",)
for _p in sorted((ROOT / "data" / "exports" / "notebooklm").glob("*.md")):
    kind = "index" if _p.stem == "INDEX" else "writeup" if _p.stem.endswith("clean-writeup") else "source pack"
    PAGES[f"data/exports/notebooklm/{_p.name}"] = (f"packs/{_p.stem.lower()}.html", "pack",
        {"index": "This page lists the study files made for each week, for use in a notebook or audio tool. ",
         "writeup": "This is a short study write-up for one week, made by the shared engine from the week's brief. ",
         "source pack": "This is a long study file for one week, made by the shared engine to load into a notebook or audio tool. "}[kind]
        + "It is for readers who study with such tools. Its words are shown as the engine wrote them; this site did not change them.")
PAGES["data/exports/BACKFILL-QUEUE.md"] = ("packs/backfill-queue.html", "pack",
    "This page is the shared engine's list of files waiting to be turned into new briefs. "
    "It is for people maintaining the course. Its words are shown as the engine wrote them.")
for _p in sorted((ROOT / "raw-material" / "frontier-sources").glob("*.md")):
    PAGES[f"raw-material/frontier-sources/{_p.name}"] = (f"sources/{_p.stem}.html", "source",
        "This is a source excerpt: notes taken from published papers and talks that the course cites. "
        "It is for readers who want to check a claim against what the source says. "
        "Its words are kept as recorded, so they are not rewritten in plain words.")
# mml/<slug>.md is the brief behind a week page: it is shown there, not on a page of its own
for w in WEEKS:
    PAGES[f"mml/{w['slug']}.md"] = (w["page"], "week", "")

# ------------------------------------------------------------------------------------------- helpers

def rel(from_page: str, to_page: str) -> str:
    return os.path.relpath(to_page, os.path.dirname(from_page) or ".").replace(os.sep, "/")


def kit_href(page: str) -> str:
    return rel("site/" + page, "kit")


def link_fn(md_path: str, page: str):
    """Map a link written in a Markdown file to a link that works from the page."""
    md_dir = os.path.dirname(md_path)

    def f(href: str):
        if re.match(r"^(https?:|mailto:|#)", href):
            return href
        path, _, frag = href.partition("#")
        target = os.path.normpath(os.path.join(md_dir, path)).replace(os.sep, "/")
        if target in PAGES:
            out = rel(page, PAGES[target][0])
        elif target.startswith("site/"):
            out = rel(page, target[5:])
        else:
            out = rel("site/" + page, target)
        return out + (f"#{frag}" if frag else "")
    return f


IMG = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+)\)\s*$")
MATH_INLINE = re.compile(r"(?<![\\$\w])\$(?![\s\d$])([^$\n]+?)(?<!\s)\$(?![\w$])")


def strip_front(text: str):
    meta = {}
    if text.startswith("---\n"):
        head, sep, rest = text[4:].partition("\n---\n")
        if sep:
            for line in head.splitlines():
                m = re.match(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$', line)
                if m and m.group(2):
                    meta[m.group(1)] = m.group(2)
            text = rest
    return meta, text


def md_blocks(text: str):
    """Markdown -> (title, blocks). Adds what the kit reader does not cover: the # title, images and $ maths."""
    lines = text.splitlines()
    # a quote that holds a list is shown as plain text and a list (the kit reader joins quote lines into one paragraph)
    k = 0
    while k < len(lines):
        if lines[k].lstrip().startswith(">"):
            j = k
            while j < len(lines) and lines[j].lstrip().startswith(">"):
                j += 1
            if any(re.match(r"^\s*>\s*[-*+]\s", ln) for ln in lines[k:j]):
                for m in range(k, j):
                    lines[m] = re.sub(r"^\s*>\s?", "", lines[m])
            k = j
        else:
            k += 1
    title, out_lines = None, []
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("$$"):
            body = s[2:]
            if body.endswith("$$") and len(body) > 2:
                tex = body[:-2]
            else:
                buf = [body] if body else []
                i += 1
                while i < len(lines) and "$$" not in lines[i]:
                    buf.append(lines[i]); i += 1
                if i < len(lines):
                    buf.append(lines[i].split("$$")[0])
                tex = "\n".join(buf)
            out_lines += ["", "\x01EQ" + json.dumps(tex.strip()), ""]
        elif re.match(r"^#\s+\S", s):
            if title is None:
                title = s[1:].strip()
            else:
                out_lines.append("## " + s[1:].strip())
        elif IMG.match(s):
            out_lines += ["", "\x01IMG" + json.dumps([IMG.match(s).group(1), IMG.match(s).group(2)]), ""]
        elif re.match(r"^\s{2,}[-*+]\s+\S", lines[i]):
            # the kit reader joins an indented line onto the item above; a nested bullet becomes its own item
            out_lines.append(MATH_INLINE.sub(lambda m: "\\(" + m.group(1) + "\\)", "- " + s[2:]))
        else:
            out_lines.append(MATH_INLINE.sub(lambda m: "\\(" + m.group(1) + "\\)", lines[i]))
        i += 1
    blocks, _, _ = R._blocks(out_lines)
    fixed = []
    for b in blocks:
        if b["type"] == "p" and b["text"].startswith("\x01EQ"):
            tex = json.loads(b["text"][3:])
            fixed.append({"type": "eq", "tex": tex, "text": tex})
        elif b["type"] == "p" and b["text"].startswith("\x01IMG"):
            alt, src = json.loads(b["text"][4:])
            fixed.append({"type": "img", "alt": alt, "src": src})
        else:
            fixed.append(b)
    return title, fixed


def block(b, links, md_path, page):
    if b["type"] == "img":
        src = links(b["src"])
        return (f'<figure class="rs-media"><div class="rs-mh"><span>{esc(b["alt"])}</span>{R.chip("Illustrative")}</div>'
                f'<div class="rs-mb"><img src="{esc(src)}" alt="{esc(b["alt"])}" loading="lazy" style="width:100%;height:auto;display:block"></div></figure>')
    return R.block_html(b, links)


def sections(blocks):
    intro, secs = [], []
    for b in blocks:
        if b["type"] == "h" and b.get("level") == 2:
            secs.append({"heading": b["text"], "blocks": []})
        elif secs:
            secs[-1]["blocks"].append(b)
        else:
            intro.append(b)
    return intro, secs


def plain_heading(h: str) -> str:
    return re.sub(r"[`*_]", "", h).strip()


# House rule: "Illustrative" is only for a drawing that shows no numbers. The page map shows the page's headings,
# so it takes "Assumed" when a heading shows a number. Numbers that order or name things do not count:
# "2. Title", "Theme 3", "Day 02", "Modules 1 and 3", "5-Rung", stage names like S3 or C1-C5, course codes.
NAME_NUMBER = re.compile(
    r"(?<![\w.,])\d{1,2}\.\s+(?=[A-Za-z]|\d{1,2}-[A-Z])"
    r"|(?<![\w.])\d{1,2}\s*·"
    r"|(?i:\b(?:step|image|piece|round|layer|part|stage|unit|item|lecture|session|slide|option|case|node|row|column"
    r"|frame|panel|example|figure|phase|level|week|days?|chapter|module|episode|talk|theme|track|pillar)s?"
    r"\s+\d{1,3}(?:\s*(?:and|–|-)\s*\d{1,3})?\b(?![.,]\d))"
    r"|\b\d{1,2}-(?=[A-Z][a-z])"
    r"|\b\d{1,2} more (?:parts?|items?|steps?) follow"
    r"|\bL-?\d{1,2}\b"
    r"|\b[A-Z]\d(?:\s*[–-]\s*[A-Z]\d)?\b"
    r"|\b[A-Z]{2,4}\s?\d{2,4}[A-Za-z]?\b")


def label_shows_number(label: str) -> bool:
    return bool(re.search(r"\d", NAME_NUMBER.sub(" ", label)))


def map_figure(title, secs, chip="Illustrative"):
    kids = [{"label": plain_heading(s["heading"])} for s in secs[:12]]
    note = f"{len(secs) - 12} more parts follow on the page" if len(secs) > 12 else ""
    root = {"label": plain_heading(title), "dark": True, "children": kids}
    if note:
        root["children"].append({"label": note})
    if chip == "Illustrative" and any(label_shows_number(k["label"]) for k in [root] + root["children"]):
        chip = "Assumed"
    return {"chip": chip, "caption": f"The map of this page: its {len(secs)} parts in reading order. Each part is a section below.",
            "chart": {"type": "tree", "title": f"The parts of this page, in order", "desc": "; ".join(k["label"] for k in kids), "root": root}}


def icon_html(slug, size=28, color="currentColor"):
    return f'<span class="ck-icn" aria-hidden="true" style="display:inline-flex;vertical-align:middle;margin-right:10px;color:{color}">' + art.icon(slug, size).replace('stroke="#2B2622"', 'stroke="currentColor" style="stroke:currentColor"') + "</span>"


def scene_section(key, panel, caption):
    svg, keylist, title = art.scene_for(key)
    sc = KS.Scene(svg, keylist, title)
    return '<section class="ck-sec" aria-label="The drawing">' + KS.scene_html(sc, panel, "Illustrative", caption) + "</section>"


def foot(eyebrow, line, buttons):
    btns = "".join(f'<a class="ck-btn{" pri" if k == 0 else ""}" href="{esc(h)}">{esc(t)}</a>' for k, (t, h) in enumerate(buttons))
    return f'<footer class="rs-close"><p class="eb">{esc(eyebrow)}</p><p class="rs-h2">{line}</p><div class="rs-btns">{btns}</div></footer>'


def shell(page, title, desc, body):
    return R.page_shell(title, desc, body, kit_href(page))

# ------------------------------------------------------------------------------------------- reading pages

ORDER_COURSE = ["whitepaper.html", "syllabus.html", "atlas.html", "survey.html", "partha-series.html", "papers-companion.html", "deck.html"]


def next_for(page, group):
    if group == "course" and page in ORDER_COURSE:
        k = ORDER_COURSE.index(page)
        if k + 1 < len(ORDER_COURSE):
            return "Open the next write-up", ORDER_COURSE[k + 1]
        return "Start with Week 1", WEEKS[0]["page"]
    if group == "survey":
        w = next((w for w in WEEKS if f"surveys/{w['slug']}.html" == page), None)
        if w:
            return f"Open Week {w['n']}", w["page"]
    return "See every page", "library.html"


def reading_page(md_path, page, group, opening):
    raw = (ROOT / md_path).read_text(encoding="utf-8")
    meta, text = strip_front(raw)
    title, blocks = md_blocks(text)
    title = title or meta.get("title") or Path(md_path).stem.replace("-", " ").capitalize()
    links = link_fn(md_path, page)
    intro, secs = sections(blocks)
    depth = page.count("/")
    home = "../" * depth + "index.html"
    lib = "../" * depth + "library.html"
    crumb = [{"label": "Home", "href": home}, {"label": GROUPS[group], "href": lib + f"#{group}"}, {"label": plain_heading(title)}]
    src_link = rel("site/" + page, md_path)
    strip_items = [{"label": "Status", "value": DRAFT if group != "pack" else "Made by the shared engine; " + DRAFT[0].lower() + DRAFT[1:]},
                   {"label": "Written from", "value": f"[{md_path}]({src_link})"}]
    if meta.get("inspection_scope"):
        strip_items.append({"label": "Read of the source", "value": meta["inspection_scope"].replace("_", " ")})
    parts = [R.hero_html(BRAND, MARK, GROUPS[group], GROUPS[group], R.turn_html(plain_heading(title)), esc(opening),
                         home=home, long=len(title) > 70, figure=map_figure(title, secs) if secs else None),
             '<main id="main" style="display:contents">', R.strip_html(strip_items, crumb)]
    if secs:
        jump = "".join(f'<li><a href="#part-{k + 1}"><i>{k + 1}</i><span>{esc(R.split_turn(plain_heading(s["heading"]))[0])}</span></a></li>' for k, s in enumerate(secs))
        parts.append(f'<nav class="ck-jump" aria-label="Jump to a part"><b>Parts</b><ol>{jump}</ol></nav>')
    if intro:
        parts.append('<section class="ck-sec"><div class="ck-prose">' + "".join(block(b, links, md_path, page) for b in intro) + "</div></section>")
    for k, s in enumerate(secs):
        parts.append(f'<section class="ck-sec" id="part-{k + 1}">' + R.section_head(f"Part {k + 1} of {len(secs)}", plain_heading(s["heading"]))
                     + '<div class="ck-prose" style="margin-top:16px">' + "".join(block(b, links, md_path, page) for b in s["blocks"]) + "</div></section>")
    parts.append("</main>")
    nt, nh = next_for(page, group)
    nh = rel(page, nh)
    parts.append(foot("Next step", esc({"course": "Keep reading, or go to the weeks.", "survey": "See the same idea as a short lesson with its lab result.",
                                         "pack": "Go back to the list of every page.", "source": "Go back to the list of every page.",
                                         "about": "Go back to the list of every page."}[group]),
                      [(nt, nh), ("See every page", lib) if nh != lib else ("Home", home)]))
    return shell(page, f"{plain_heading(title)} · {BRAND}", opening.split(". ")[0] + ".", "\n".join(parts)), title

# ------------------------------------------------------------------------------------------- week pages

def load_labs():
    d = json.loads((ROOT / "data" / "exports" / "lab-verification-results.json").read_text())
    return {l["lab_id"]: l for l in d["labs"]}


def week_doc(w, labs):
    p = json.loads((ROOT / "mml" / f"{w['slug']}.json").read_text())
    wl, fam, ev = p["why_ladder"], p["familiar_situation"], p["evidence"]
    lab = labs.get(w["lab"], {})
    terms = [{"type": "table", "head": ["Term", "What it means in plain words"], "rows": [[t["term"], t["plain_anchor"]] for t in p["precise_terms"]], "plain": True}]
    concepts = [{"type": "table", "head": ["Everyday word", "What it means here"], "rows": [[c["word"], c["meaning"]] for c in p["concepts"]], "plain": True}]
    ideas = [
        {"heading": "The short answer, in everyday words", "point": p["question_and_purpose"],
         "blocks": [{"type": "p", "text": p["layer_1_plain_answer"]}] + concepts},
        {"heading": "Why it works, one step at a time",
         "blocks": [{"type": "steps", "items": [f"**What changed.** {wl['what_changed']}", f"**Why it helps.** {wl['why_it_helps']}",
                                                f"**Why that matters.** {wl['why_that_matters']}",
                                                f"**The limit underneath.** This week rests on {LIMITS.get(wl['fundamental_limit'], wl['fundamental_limit'])} (`{wl['fundamental_limit']}`).",
                                                f"**How to prove it wrong.** {wl['disproof_test']}"]}]},
        {"heading": "Where you see it",
         "blocks": [{"type": "p", "text": fam["example"]}, {"type": "p", "text": wl["simple_picture"]},
                    {"type": "careful", "text": fam["what_analogy_does_not_preserve"]}]},
        {"heading": "How it runs, step by step",
         "blocks": [{"type": "steps", "items": p["mechanism"]}, {"type": "h", "level": 3, "text": "How the parts affect each other"},
                    {"type": "list", "items": p["relationships"]}]},
        {"heading": "The technical words, tied to plain meanings", "blocks": terms},
    ]
    if lab:
        ideas.append({"heading": "What the lab shows, and what it cannot",
                      "blocks": [{"type": "p", "text": f"The lab [`labs/{w['lab']}.py`](../labs/{w['lab']}.py) is a small simulation that runs on an ordinary computer. "
                                                       "Every number from it is a simulation result, not a measurement of a real system."},
                                 {"type": "table", "head": ["What the lab counts (Simulated)", "Value"],
                                  "rows": [[k.replace("_", " "), str(v)] for k, v in lab["metrics"].items()], "plain": True},
                                 {"type": "careful", "text": "These values come from the lab's own simple model. They show the direction of an effect, not its size in a real system."}]})
    doc = {
        "lecture": w["n"], "title": w["title"], "question": p["title"], "answer": p["layer_1_plain_answer"],
        "answer_short": w["title"] + ".", "opening": w["opening"], "figure": w["figure"],
        "context": [{"label": "Status", "value": DRAFT}, {"label": "Limit underneath", "value": LIMITS.get(wl["fundamental_limit"], "")},
                    {"label": "Labels", "value": "Simulated: from this course's labs. Measured: reported by a cited source."}],
        "ideas": ideas,
        "open": {"heading": "Where it stops working", "blocks": [{"type": "p", "text": p["boundary"]}, {"type": "careful", "text": ev["what_proof_does_not_establish"]}]},
        "check": {"heading": "Try it on a new case", "items": [
            {"q": p["transfer"]["scenario"] + " " + p["transfer"]["question"],
             "a": f"**A strong answer:** {p['rubric']['strong']} **A partial answer:** {p['rubric']['partial']} **A common mistake:** {p['rubric']['misconception']}"},
            {"q": "A critic disagrees. What test would settle it?", "a": p["challenge"]}]},
        "connections": {"heading": "Read further: the long survey, the lab and the brief", "items": [
            {"title": "The deep survey", "href": f"surveys/{w['slug']}.html", "text": "The long read behind this week, with every source pinned."},
            {"title": "The lab", "href": f"../labs/{w['lab']}.py", "text": "The simulation file. Run all labs with `python3 labs/run_all_labs.py`."},
            {"title": "The brief as data", "href": f"../mml/{w['slug']}.json", "text": "This page is built from this file; its Markdown copy is `mml/" + w["slug"] + ".md`."}]},
        "sources": [f"Brief written from `{ev['source']}`, SHA-256 `{ev.get('source_sha256', 'not recorded')}`, read: {ev.get('inspection_scope', 'not stated').replace('_', ' ')}."]
                   + list(ev.get("source_spans", [])) + [f"Review status: `{p['revision_data']['review_status']}`; claims allowed: `{str(p['revision_data']['claims_allowed']).lower()}`."],
    }
    return doc


def week_page(w, labs):
    doc = week_doc(w, labs)
    nav = {"home": "index.html", "index": "library.html#weeks"}
    if w["n"] > 1:
        pw = WEEKS[w["n"] - 2]; nav["prev"] = {"href": pw["page"], "title": f"Week {pw['n']}: {pw['title']}", "text": ""}
    if w["n"] < len(WEEKS):
        nw = WEEKS[w["n"]]; nav["next"] = {"href": nw["page"], "title": f"Week {nw['n']}: {nw['title']}", "text": ""}
    else:
        nav["next"] = {"href": "whitepaper.html", "title": "The big-picture paper", "text": "The whole course in one long read."}
    out = R.render_lecture(doc, kit_href(w["page"]), {"title": BRAND, "mark": MARK, "count": len(WEEKS)}, None, nav)
    p = json.loads((ROOT / "mml" / f"{w['slug']}.json").read_text())
    scene = scene_section(w["slug"], f"Week {w['n']} · what it looks like", "A drawing of the real system this week is about. It carries no numbers; the numbers are in the chart above and the lab table below.")
    out = out.replace('<nav class="ck-jump"', scene + '<nav class="ck-jump"', 1)
    out = out.replace(f'<p class="eb">Lecture {w["n"]} · one question', f'<p class="eb">{icon_html(w["slug"], color="var(--peach)")}Lecture {w["n"]} · one question', 1)
    out = (out.replace(f"Lecture {w['n']} · one question", f"Week {w['n']} · one question").replace(f"Lecture {w['n']} of {len(WEEKS)}", f"Week {w['n']} of {len(WEEKS)}")
              .replace(f"Lecture {w['n']} · {w['title']}", f"Week {w['n']} · {w['title']}").replace(f"Lecture {w['n']}, in one line", f"Week {w['n']}, in one line")
              .replace(f"<title>Lecture {w['n']}: ", f"<title>Week {w['n']}: ").replace(">All lectures<", ">Every page<").replace("Why this lecture", "Why this week"))
    return out

# ------------------------------------------------------------------------------------------- home and library

def loop_figure():
    return {"chip": "Illustrative", "caption": "The loop this course studies, in five steps. A person picks the goal at the start and signs off at the end.",
            "chart": {"type": "flow", "title": "The AI-for-systems loop in five steps", "cols": 2, "rows": 3,
                      "desc": "A person picks one rule and one score. An AI writes new versions of the rule. A separate checker tests each version. Versions that pass are timed. The best ones go back to the AI for the next round, and a person signs off.",
                      "nodes": [{"id": "pick", "label": "1 · Pick one rule and one score", "col": 0, "row": 0, "dashed": True},
                                {"id": "gen", "label": "2 · AI writes new versions", "col": 1, "row": 0, "dark": True},
                                {"id": "ver", "label": "3 · Separate checker tests each", "col": 1, "row": 1},
                                {"id": "meas", "label": "4 · Time the ones that pass", "col": 1, "row": 2},
                                {"id": "keep", "label": "5 · Keep the best, a person signs off", "col": 0, "row": 2}],
                      "edges": [{"from": "pick", "to": "gen", "route": "h"}, {"from": "gen", "to": "ver", "route": "v"},
                                {"from": "ver", "to": "meas", "route": "v", "label": "passes"}, {"from": "meas", "to": "keep", "route": "h"},
                                {"from": "keep", "to": "pick", "route": "v", "label": "next round"}]}}


def home_page(titles):
    steps = ["**Pick one rule and one score.** People choose a small piece of a system, such as the rule that decides which machine runs a job. They choose one number to judge it by, such as cost in dollars.",
             "**An AI writes new versions.** A program that writes code proposes many edits to that rule. It edits the rule's logic, not only its settings.",
             "**A separate checker tests each version.** A program that is not the AI runs every version against fixed tests. Any version that breaks a rule or cheats a test is thrown out.",
             "**Time the versions that pass.** The survivors run on a simulator or real machines. The measurements record how fast each one is and why the slow ones waited.",
             "**Keep the best, and keep a way back.** The best versions and their error reports go into the next round. A person reviews the final version, and the old rule stays ready as a fallback."]
    doors = "".join(f'<a class="card ck-door" href="{w["page"]}"><div class="rs-pic">{art.icon(w["slug"], 64)}</div><p class="rs-k">Week {w["n"]} · limit: {esc(LIMITS[json.loads((ROOT / "mml" / (w["slug"] + ".json")).read_text())["why_ladder"]["fundamental_limit"]])}</p>'
                    f'<h3>{esc(w["title"])}</h3><p class="rs-ans">{esc(w["opening"].split(". ")[0])}.</p></a>' for w in WEEKS)
    reads = "".join(f'<a class="ck-row" href="{p}"><span class="rs-n">{k + 1}</span><b>{esc(plain_heading(titles.get(p, p)))}</b><span>{esc(next(v[2] for v in PAGES.values() if v[0] == p).split(". ")[0])}.</span></a>'
                    for k, p in enumerate(ORDER_COURSE))
    n_md = sum(1 for v in PAGES.values() if v[1] != "week")
    body = [R.hero_html(BRAND, MARK, "Course home", "An eight-week course · draft",
                        'How AI helps build computer systems: <i>it writes new versions of a rule, and a separate checker decides which to keep.</i>',
                        "This course explains, in plain words, how AI programs now write, test and tune the rules that run computers, from code down to chips and data centers. "
                        "It is for curious readers with no background in computing. "
                        "You will leave knowing how the loop works, why the checker must be separate, and where the method fails.",
                        extra='<div class="rs-btns"><a class="ck-btn" href="week-01.html">Start with Week 1</a><a class="ck-btn" href="library.html">See every page</a></div>',
                        long=True, figure=loop_figure()),
            '<main id="main" style="display:contents">',
            R.strip_html([{"label": "Status", "value": DRAFT}, {"label": "Weeks", "value": f"{len(WEEKS)} (Measured: count of week briefs in `mml/`)"},
                          {"label": "Reading pages", "value": f"{n_md} (Measured: count of Markdown files shown on this site)"},
                          {"label": "Labs", "value": "8 small simulations; their numbers are labelled Simulated"}], "Course home"),
            scene_section("home", "The loop, drawn", "The five steps every week of the course comes back to. The rust box marks the step this course cares most about: the separate checker."),
            '<section class="ck-sec">' + R.section_head("The loop", "Five steps: people set the goal, and a separate checker guards every round")
            + '<div class="ck-prose" style="margin-top:16px"><ol class="ck-steps">' + "".join(f"<li><div>{R.inline(s)}</div></li>" for s in steps) + "</ol></div></section>",
            '<section class="ck-sec" id="weeks">' + R.section_head("Eight weeks", "One question a week, each with a lab and a long survey") + f'<div class="g4">{doors}</div></section>',
            '<section class="ck-sec">' + R.section_head("Longer reads", "Seven write-ups that tie the weeks together") + f'<div class="ck-rows">{reads}</div></section>',
            '<section class="ck-sec">' + R.section_head("Also here", "The study workbench, earlier pages and downloads")
            + '<div class="ck-rows">'
            + '<a class="ck-row" href="learn.html"><span class="rs-n">1</span><b>Active learning workbench</b><span>Quizzes for each week, made by the shared engine.</span></a>'
            + '<a class="ck-row" href="library.html#earlier"><span class="rs-n">2</span><b>Earlier pages</b><span>The hand-made pages this site had before, kept as they were.</span></a>'
            + '<a class="ck-row" href="../exports/conference-pack/ai-for-systems-unified-deck.pdf"><span class="rs-n">3</span><b>The talk as a PDF</b><span>The conference slides, ready to print.</span></a>'
            + "</div></section>",
            '<p class="rs-src">Every claim in the write-ups names its source file. Numbers carry a label: Measured when a cited source reports them, Simulated when they come from this course\'s labs, Planning estimate, Assumed or Not known otherwise. ' + DRAFT + "</p>",
            "</main>",
            foot("Start here", "Week 1 shows the whole loop on one real rule. <i>Every later week changes one part of it.</i>",
                 [("Start with Week 1", "week-01.html"), ("See every page", "library.html")])]
    return shell("index.html", f"{BRAND} · an eight-week course in plain words",
                 "How AI writes, tests and tunes the rules that run computer systems, explained in plain words.", "\n".join(body)).replace(
        'class="ck-btn pri" href="week-01.html">Start with Week 1</a><a class="ck-btn" href="library.html">See every page</a></div></footer>',
        'class="ck-btn" href="week-01.html">Start with Week 1</a><a class="ck-btn" href="library.html">See every page</a></div></footer>')


def library_page(titles):
    groups = {"weeks": [], "course": [], "survey": [], "pack": [], "source": [], "about": []}
    for w in WEEKS:
        groups["weeks"].append((w["page"], f"Week {w['n']}: {w['title']}", f"Built from mml/{w['slug']}.json"))
    for md, (page, g, _) in PAGES.items():
        if g == "week":
            continue
        groups[g].append((page, plain_heading(titles.get(page, page)), md))
    names = {"weeks": "The eight weeks", **GROUPS}
    secs = []
    for g, items in groups.items():
        if g == "course":
            items.sort(key=lambda t: ORDER_COURSE.index(t[0]) if t[0] in ORDER_COURSE else 99)
        rows = "".join(f'<a class="ck-row" href="{esc(p)}"><span class="rs-n">{k + 1}</span><b>{icon_html(WEEKS[k]["slug"], 22) if g == "weeks" else ""}{esc(t)}</b><span><code>{esc(s)}</code></span></a>' for k, (p, t, s) in enumerate(items))
        secs.append(f'<section class="ck-sec" id="{g}">' + R.section_head(f"{len(items)} pages", names[g]) + f'<div class="ck-rows">{rows}</div></section>')
    earlier = sorted(p.name for p in (SITE / "earlier").glob("*.html"))
    rows = "".join(f'<a class="ck-row" href="earlier/{esc(n)}"><span class="rs-n">{k + 1}</span><b>{esc(n)}</b><span>Kept as it was before this redesign.</span></a>' for k, n in enumerate(earlier))
    secs.append('<section class="ck-sec" id="earlier">' + R.section_head(f"{len(earlier)} pages", "Earlier pages")
                + '<p class="rs-in">The hand-made pages the site had before this redesign. Their words and look are unchanged.</p>' + f'<div class="ck-rows">{rows}</div></section>')
    total = sum(len(v) for v in groups.values()) + len(earlier)
    bars = {"type": "bars", "title": "Pages on this site, by group", "desc": "; ".join(f"{names[g]}: {len(v)}" for g, v in groups.items()) + f"; Earlier pages: {len(earlier)}",
            "items": [{"label": names[g], "value": len(v)} for g, v in groups.items()] + [{"label": "Earlier pages", "value": len(earlier)}]}
    body = [R.hero_html(BRAND, MARK, "Every page", "Every page",
                        "Every page on this site, <i>grouped by what it is.</i>",
                        "This list holds every page of the course, from the eight weeks to the source excerpts. "
                        "It is for readers looking for one file, and for anyone checking that nothing is missing. "
                        "Each row names the file the page is built from.",
                        home="index.html", figure={"chip": "Measured", "caption": f"Count of pages in each group, {total} in all, taken from this site's own files.", "chart": bars}),
            '<main id="main" style="display:contents">', R.strip_html([{"label": "Status", "value": DRAFT}], [{"label": "Home", "href": "index.html"}, {"label": "Every page"}])]
    body += secs
    body += ['<p class="rs-src">Not shown as pages: the copied social-media posts in <code>raw-material/uploaded/linkedin/</code> (kept as evidence files only), the agent instructions in <code>AGENTS.md</code>, and the kit\'s own notes in <code>kit/</code>.</p>',
             "</main>", foot("Next step", "New here? <i>Start with the home page and Week 1.</i>", [("Start with Week 1", "week-01.html"), ("Home", "index.html")])]
    return shell("library.html", f"Every page · {BRAND}", "Every page of the AI for Systems course, grouped.", "\n".join(body))

# ------------------------------------------------------------------------------------------- build and check

RAW_MD = re.compile(r"(^|\s)(#{1,6} |\*\*[^*<]+\*\*|\[[^\]]+\]\([^)]+\)|^\s*[-*] |```|\$\$)", re.M)


def visible_text(h):
    h = re.sub(r"<(script|style|pre|code)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r'<span class="katex.*?</span></span></span>', " ", h, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", "\n", h))


def build(check=False):
    labs = load_labs()
    written, titles, problems = [], {}, []
    for md, (page, group, opening) in PAGES.items():
        if group == "week":
            continue
        out, title = reading_page(md, page, group, opening)
        titles[page] = title
        dest = SITE / page
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(out, encoding="utf-8")
        written.append(page)
    for w in WEEKS:
        (SITE / w["page"]).write_text(week_page(w, labs), encoding="utf-8")
        written.append(w["page"])
    (SITE / "index.html").write_text(home_page(titles), encoding="utf-8"); written.append("index.html")
    (SITE / "library.html").write_text(library_page(titles), encoding="utf-8"); written.append("library.html")
    for page in written:
        txt = visible_text((SITE / page).read_text(encoding="utf-8"))
        for m in RAW_MD.finditer(txt):
            problems.append(f"{page}: raw Markdown {m.group(0).strip()[:40]!r}")
        if re.search(r"(?<![\\\w])\$[^$\s\d][^$\n]*\$", txt):
            problems.append(f"{page}: raw $ maths")
    print(f"wrote {len(written)} pages")
    for p in problems[:50]:
        print("CHECK:", p)
    if check and problems:
        sys.exit(1)
    return written


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if a page shows raw Markdown")
    build(ap.parse_args().check)
