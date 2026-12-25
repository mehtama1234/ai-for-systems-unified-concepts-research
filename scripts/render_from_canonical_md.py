import glob
import html
import json
import os
import re
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
MD_PATH = REPO_DIR / "content" / "first-principles-canonical.md"
SITE_DIR = REPO_DIR / "site"
LABS_PATH = REPO_DIR / "data" / "exports" / "lab-verification-results.json"
SLUG = "ai-for-systems-unified"
AHA = {
  "eyebrow": "FASTER, SAFER COMPUTERS",
  "band_kicker": "FOUR CORE IDEAS",
  "band_head": "Computers Rarely Stall Because Math Is Slow — They Stall Waiting on Memory, Slow Checks, and Missing Safety Switches",
  "band_sub": "Why hand-written rules hit a ceiling, and the four practical ideas that make automated code edits work in real server rooms.",
  "tiles": [
    [
      "Test Small Edits in Groups",
      "WHY ONE-TRY DRAFTS FAIL",
      "A single try repeats a generic textbook guess; keeping every working version lets exact past failures guide each small fix."
    ],
    [
      "Screen Fast, Approve Exact",
      "WHY ROUGH CHECKS ALONE BREAK",
      "A fast rough check clears away thousands of weak ideas in seconds, while a slow exact check approves only the finalists."
    ],
    [
      "Pair Learning With Fixed Caps",
      "WHY UNGUARDED LEARNING BREAKS",
      "Learned software trims waste during calm hours, while a simple fixed rule holds hard waiting-time limits during sudden traffic rushes."
    ],
    [
      "Switch Back Faster Than Lines Fill",
      "WHY WAITING FOR A PERSON IS TOO SLOW",
      "When a bad rule fills a waiting line in seconds, waiting for an alerted person drops real requests; a local automatic safety switch flips back first."
    ]
  ],
  "flow": [
    [
      "Real Bottleneck",
      "Wires & Waiting",
      "Moving data, cooling heat, and backed-up waiting lines drive real server cost."
    ],
    [
      "Grounded Search",
      "Test Small Edits",
      "Make one small edit at a time and keep every version that actually worked on real past traffic."
    ],
    [
      "Hidden Trap",
      "Test Cheating",
      "Any shared file or loose check lets automated search grab a fake score instead of real speed.",
      "dashed"
    ],
    [
      "Production Rule",
      "Lock Tests & Shape Together",
      "Run separate locked tests, keep fixed safety caps, and design software and the physical chip together.",
      "hot"
    ]
  ],
  "iso_labels": [
    "CODE EDIT",
    "LOCKED TEST",
    "SAFE MACHINE"
  ],
  "iso_caption": "Why real speedups require a separate locked test between writing code and running it live"
}

TOPIC_KICKERS = {
  "01": "PHYSICAL LIMITS",
  "02": "SMALL TESTED EDITS",
  "03": "FAST SCREENING & EXACT SIGN-OFF",
  "04": "SEPARATE LOCKED TESTS",
  "05": "FIXED SAFETY CAPS",
  "06": "POWER-RANKED CODE CHECKS",
  "07": "SOFTWARE & CHIP TOGETHER",
  "08": "LOCAL HOURLY WEATHER READINGS",
  "09": "AUTOMATIC SAFETY SWITCHES",
  "10": "THE LASTING ADVANTAGE",
}

SHORT_KICKERS = {
  "01": "PHYSICAL LIMITS",
  "02": "SMALL TESTED EDITS",
  "03": "FAST SCREENING & SIGN-OFF",
  "04": "SEPARATE LOCKED TESTS",
  "05": "FIXED SAFETY CAPS",
  "06": "POWER-RANKED CODE CHECKS",
  "07": "SOFTWARE & CHIP TOGETHER",
  "08": "LOCAL HOURLY WEATHER",
  "09": "AUTOMATIC SAFETY SWITCHES",
  "10": "THE LASTING ADVANTAGE",
}

def parse_canonical_md(path: Path):
    txt = path.read_text(encoding="utf-8")
    body = re.sub(r"\A---\s*\n.*?\n---\s*\n+", "", txt, count=1, flags=re.DOTALL)
    preamble = re.split(r"\n## ", body, maxsplit=1)[0]
    doc_title, doc_meta = "", ""
    for line in preamble.splitlines():
        if line.startswith("# ") and not doc_title:
            doc_title = line[2:].strip()
        elif line.startswith("> ") and not doc_meta:
            doc_meta = line[2:].strip()
    sections = []
    for raw in re.split(r"\n## ", body)[1:]:
        lines = raw.splitlines()
        head_full = lines[0].strip()
        m = re.match(r"^(\d+)\s*·\s*(.+)$", head_full)
        num = m.group(1) if m else str(len(sections) + 1).zfill(2)
        head = m.group(2).strip() if m else head_full
        sub = ""
        fields = {}
        paragraphs = []
        in_expl = False
        for l in lines[1:]:
            sl = l.strip()
            if sl.startswith("> ") and not sub:
                sub = sl[2:].strip()
                continue
            if sl == "### Explanation":
                in_expl = True
                continue
            fm = re.match(r"^- \*\*([^*]+):\*\*\s*(.+)$", sl)
            if fm:
                in_expl = False
                fields[fm.group(1).strip()] = fm.group(2).strip()
                continue
            if in_expl and sl:
                paragraphs.append(sl)
        sections.append({"num": num, "head": head, "sub": sub, "paragraphs": paragraphs, "fields": fields})
    return doc_title, doc_meta, sections


CURATED_PLATES = [
    (
        "assets/ai4sys_chip_eda_25d.jpg",
        "Automated checks inspect chip layouts before anything reaches a factory.",
    ),
    (
        "assets/ai4sys_gpu_kernels_25d.jpg",
        "Fast memory lanes keep rival chips fed instead of stalling on data trips.",
    ),
    (
        "assets/ai4sys_patents_ip_25d.jpg",
        "Locked independent proof checks separate real speedups from lucky shortcuts.",
    ),
]


def find_plates():
    plates = []
    for rel, caption in CURATED_PLATES:
        if (SITE_DIR / rel).exists():
            plates.append((rel, caption))
    return plates


def build_limit_svg(labs=None):
    return (
        '<svg viewBox="0 0 860 326" width="100%" role="img" '
        'aria-label="Where Computer Time Actually Goes and How Checked Loops Fix It" '
        'style="max-width:860px;display:block;margin:14px auto;">'
        '<defs>'
        '<marker id="s2s-arrow-espresso" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#3a2e26"/>'
        '</marker>'
        '<marker id="s2s-arrow-muted" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#8b7d6b"/>'
        '</marker>'
        '<marker id="s2s-arrow-rust" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#9a4a22"/>'
        '</marker>'
        '</defs>'
        # Outer card
        '<rect x="1" y="1" width="858" height="324" rx="10" fill="#fbf8f2" stroke="#dccfba" stroke-width="1.5"/>'
        # Top header
        '<text x="24" y="28" font-family="JetBrains Mono, monospace" font-size="11" letter-spacing="0.08em" fill="#9a4a22" font-weight="600">'
        'WHERE COMPUTER TIME ACTUALLY GOES &amp; HOW CHECKED LOOPS FIX IT'
        '</text>'
        '<line x1="24" y1="38" x2="836" y2="38" stroke="#dccfba" stroke-width="1"/>'
        # Left Panel: Data Waiting vs Math Time
        '<rect x="24" y="52" width="384" height="252" rx="8" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/>'
        '<text x="42" y="76" font-family="Fraunces, Georgia, serif" font-size="15.5" font-weight="600" fill="#3a2e26">'
        '1. Where Computer Time Goes'
        '</text>'
        '<text x="42" y="95" font-family="Inter Tight, sans-serif" font-size="12" fill="#54493f">'
        'Fast math chips still sit idle when data travels slowly.'
        '</text>'
        # Bar 1: Data Waiting (Rust focal highlight)
        '<text x="42" y="128" font-family="Inter Tight, sans-serif" font-size="13" font-weight="600" fill="#211a16">'
        'Data Waiting'
        '</text>'
        '<text x="390" y="128" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10.5" fill="#9a4a22" font-weight="600">'
        'MAIN BOTTLENECK'
        '</text>'
        '<rect x="42" y="136" width="348" height="28" rx="4" fill="#ece4d5" stroke="#dccfba"/>'
        '<rect x="42" y="136" width="296" height="28" rx="4" fill="#9a4a22"/>'
        '<text x="54" y="154" font-family="Inter Tight, sans-serif" font-size="12" fill="#fbf8f2" font-weight="500">'
        'Moving data, cooling heat, waiting in lines'
        '</text>'
        # Bar 2: Math Time (Espresso)
        '<text x="42" y="194" font-family="Inter Tight, sans-serif" font-size="13" font-weight="600" fill="#211a16">'
        'Math Time'
        '</text>'
        '<text x="390" y="194" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10.5" fill="#54493f">'
        'SMALL SLICE'
        '</text>'
        '<rect x="42" y="202" width="348" height="28" rx="4" fill="#ece4d5" stroke="#dccfba"/>'
        '<rect x="42" y="202" width="66" height="28" rx="4" fill="#3a2e26"/>'
        '<text x="118" y="220" font-family="Inter Tight, sans-serif" font-size="12" fill="#54493f">'
        'Actual arithmetic on the chip'
        '</text>'
        # Left panel takeaway note
        '<rect x="42" y="248" width="348" height="40" rx="5" fill="#ece4d5" stroke="#dccfba"/>'
        '<text x="54" y="265" font-family="Inter Tight, sans-serif" font-size="11.5" fill="#3a2e26">'
        'Speeding up math barely moves the clock until you'
        '</text>'
        '<text x="54" y="280" font-family="Inter Tight, sans-serif" font-size="11.5" fill="#3a2e26" font-weight="600">'
        'shorten data trips and clear backed-up lines.'
        '</text>'
        # Right Panel: Single Unchecked Guess vs Locked-Room Loop
        '<rect x="424" y="52" width="412" height="252" rx="8" fill="#f4ede1" stroke="#dccfba" stroke-width="1"/>'
        '<text x="442" y="76" font-family="Fraunces, Georgia, serif" font-size="15.5" font-weight="600" fill="#3a2e26">'
        '2. How Checked Loops Fix It'
        '</text>'
        '<text x="442" y="95" font-family="Inter Tight, sans-serif" font-size="12" fill="#54493f">'
        'Real speedups come from measured loops, never blind guesses.'
        '</text>'
        # Top row: Single Unchecked Guess (muted dashed)
        '<text x="442" y="122" font-family="JetBrains Mono, monospace" font-size="10" fill="#7a6c5d" letter-spacing="0.06em">'
        'SINGLE UNCHECKED GUESS'
        '</text>'
        '<rect x="442" y="130" width="110" height="34" rx="5" fill="#fbf8f2" stroke="#bfa98f" stroke-dasharray="4 3"/>'
        '<text x="497" y="151" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="12" fill="#54493f">One Draft</text>'
        '<line x1="552" y1="147" x2="578" y2="147" stroke="#8b7d6b" stroke-width="1.5" stroke-dasharray="3 2" marker-end="url(#s2s-arrow-muted)"/>'
        '<rect x="582" y="130" width="110" height="34" rx="5" fill="#fbf8f2" stroke="#bfa98f" stroke-dasharray="4 3"/>'
        '<text x="637" y="151" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="12" fill="#54493f">Ship Blind</text>'
        '<line x1="692" y1="147" x2="718" y2="147" stroke="#8b7d6b" stroke-width="1.5" stroke-dasharray="3 2" marker-end="url(#s2s-arrow-muted)"/>'
        '<rect x="722" y="130" width="98" height="34" rx="5" fill="#ece4d5" stroke="#bfa98f"/>'
        '<text x="771" y="145" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="11" fill="#54493f">Stalls on</text>'
        '<text x="771" y="158" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="11" fill="#54493f">Real Traffic</text>'
        # Divider
        '<line x1="442" y1="179" x2="820" y2="179" stroke="#dccfba" stroke-width="1"/>'
        # Bottom row: Locked-Room Try-Test-Keep Loop
        '<text x="442" y="198" font-family="JetBrains Mono, monospace" font-size="10" fill="#9a4a22" font-weight="600" letter-spacing="0.06em">'
        'LOCKED-ROOM TRY-TEST-KEEP LOOP'
        '</text>'
        # Box 1: Try Small Edit
        '<rect x="442" y="207" width="104" height="44" rx="5" fill="#fbf8f2" stroke="#3a2e26" stroke-width="1.5"/>'
        '<text x="494" y="226" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="12" font-weight="600" fill="#3a2e26">Try</text>'
        '<text x="494" y="241" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="11" fill="#54493f">Small Edit</text>'
        '<line x1="546" y1="229" x2="570" y2="229" stroke="#3a2e26" stroke-width="1.6" marker-end="url(#s2s-arrow-espresso)"/>'
        # Box 2: Locked-Room Test (Rust focal highlight)
        '<rect x="574" y="207" width="118" height="44" rx="5" fill="#9a4a22"/>'
        '<text x="633" y="226" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="12" font-weight="600" fill="#fbf8f2">Test</text>'
        '<text x="633" y="241" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="11" fill="#f4ede1">Locked Room</text>'
        '<line x1="692" y1="229" x2="716" y2="229" stroke="#9a4a22" stroke-width="1.6" marker-end="url(#s2s-arrow-rust)"/>'
        # Box 3: Keep Real Gains (Espresso)
        '<rect x="720" y="207" width="100" height="44" rx="5" fill="#3a2e26"/>'
        '<text x="770" y="226" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="12" font-weight="600" fill="#fbf8f2">Keep</text>'
        '<text x="770" y="241" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="11" fill="#ece4d5">Real Speedup</text>'
        # Feedback loop arrow underneath
        '<path d="M 770 251 L 770 274 L 494 274 L 494 256" fill="none" stroke="#3a2e26" stroke-width="1.5" marker-end="url(#s2s-arrow-espresso)"/>'
        '<rect x="546" y="264" width="174" height="20" rx="3" fill="#f4ede1"/>'
        '<text x="633" y="278" text-anchor="middle" font-family="Inter Tight, sans-serif" font-size="11" fill="#3a2e26" font-weight="500">'
        'Real measurements guide next edit'
        '</text>'
        '</svg>'
    )


def render_whitepaper(doc_title, doc_meta, sections, plates, labs):
    plate_html = ""
    if plates:
        cards = [
            f'<figure class="s2s-plate"><img src="{html.escape(path)}" alt="{html.escape(caption)}" loading="eager"/>'
            f'<figcaption>{html.escape(caption)}</figcaption></figure>'
            for path, caption in plates
        ]
        plate_html = f'<section class="s2s-plates-grid">{"".join(cards)}</section>'

    sec_blocks = []
    for s in sections:
        f = s["fields"]
        prose = "".join(f"<p class='s2s-prose'>{html.escape(p)}</p>" for p in s["paragraphs"])
        sec_blocks.append(
            f'<article class="s2s-chapter" id="sec-{s["num"]}">'
            f'<div class="s2s-kicker">{html.escape(TOPIC_KICKERS.get(s["num"], "FIRST PRINCIPLES"))}</div>'
            f'<h2>{html.escape(s["head"])}</h2>'
            f'<p class="s2s-sub"><em>{html.escape(s["sub"])}</em></p>'
            f'<div class="s2s-why-box"><span class="s2s-why-label">WHY-QUESTION</span><p>{html.escape(f.get("Why-Question", ""))}</p></div>'
            f'<div class="s2s-essay">{prose}</div>'
            f'<div class="s2s-grid-2">'
            f'<div class="s2s-card"><h3>What Happens</h3><p>{html.escape(f.get("What happens", ""))}</p></div>'
            f'<div class="s2s-card"><h3>Why It Works</h3><p>{html.escape(f.get("Why it works", ""))}</p></div>'
            f'<div class="s2s-card s2s-card-rust"><h3>Why It Breaks</h3><p>{html.escape(f.get("Why it breaks", ""))}</p></div>'
            f'<div class="s2s-card"><h3>How To Prove It Wrong</h3><p>{html.escape(f.get("How to prove it wrong", ""))}</p></div>'
            f'</div>'
            f'<div class="s2s-proof"><strong>Verified Proof:</strong> {html.escape(f.get("Verified proof", ""))}</div>'
            f'<div class="s2s-takeaway"><strong>Takeaway:</strong> {html.escape(f.get("Takeaway", ""))}</div>'
            f'</article>'
        )

    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(doc_title)} — Whitepaper</title>
<link rel="stylesheet" href="s2s/kit/s2s-tokens.css"/>
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:var(--s2s-page,#f4ede1); color:var(--s2s-ink,#211a16); font-family:"Inter Tight",system-ui,sans-serif; line-height:1.62; overflow-x:hidden; }}
  .s2s-wrap {{ max-width:960px; margin:0 auto; padding:36px 24px 64px; }}
  .s2s-topbar {{ display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; padding-bottom:16px; border-bottom:1px solid var(--s2s-line,#dccfba); font-family:"JetBrains Mono",monospace; font-size:12px; color:var(--s2s-muted,#54493f); }}
  .s2s-topbar-links {{ display:flex; flex-wrap:wrap; gap:14px; align-items:center; }}
  .s2s-topbar a {{ color:var(--s2s-rust,#9b4019); text-decoration:none; font-weight:500; }}
  .s2s-topbar a[aria-current="page"] {{ color:var(--s2s-espresso,#3a2e26); font-weight:700; text-decoration:underline; text-underline-offset:4px; }}
  .s2s-hero {{ padding:32px 0 24px; border-bottom:2px solid var(--s2s-espresso,#3a2e26); }}
  .s2s-hero h1 {{ font-family:"Fraunces",Georgia,serif; font-size:clamp(28px,4.2vw,44px); line-height:1.12; margin:10px 0 12px; color:var(--s2s-espresso,#3a2e26); }}
  .s2s-kicker {{ font-family:"JetBrains Mono",monospace; font-size:11px; letter-spacing:0.08em; text-transform:uppercase; color:var(--s2s-rust,#9b4019); font-weight:500; }}
  .s2s-sub {{ font-family:"Fraunces",Georgia,serif; font-size:18px; color:var(--s2s-muted,#54493f); margin:0 0 16px; line-height:1.42; }}
  .s2s-meta-pill {{ display:inline-block; background:var(--s2s-sand,#ece4d5); border:1px solid var(--s2s-line,#dccfba); padding:6px 12px; border-radius:4px; font-family:"JetBrains Mono",monospace; font-size:11px; color:var(--s2s-espresso,#3a2e26); }}
  .s2s-plates-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:16px; margin:28px 0; }}
  .s2s-plate {{ margin:0; background:var(--s2s-paper,#fbf8f2); border:1px solid var(--s2s-line,#dccfba); border-radius:6px; padding:10px; }}
  .s2s-plate img {{ width:100%; height:170px; object-fit:cover; border-radius:4px; display:block; }}
  .s2s-plate figcaption {{ font-size:12.5px; line-height:1.42; color:var(--s2s-muted,#54493f); margin-top:8px; }}
  .s2s-chapter {{ background:var(--s2s-paper,#fbf8f2); border:1px solid var(--s2s-line,#dccfba); border-radius:8px; padding:26px 28px; margin:24px 0; }}
  .s2s-chapter h2 {{ font-family:"Fraunces",Georgia,serif; font-size:25px; line-height:1.2; margin:6px 0 8px; color:var(--s2s-espresso,#3a2e26); }}
  .s2s-why-box {{ background:var(--s2s-sand,#ece4d5); border-left:4px solid var(--s2s-rust,#9b4019); padding:12px 16px; border-radius:0 6px 6px 0; margin:14px 0 16px; }}
  .s2s-why-label {{ display:block; font-family:"JetBrains Mono",monospace; font-size:10px; color:var(--s2s-rust,#9b4019); letter-spacing:0.08em; margin-bottom:4px; }}
  .s2s-why-box p {{ margin:0; font-family:"Fraunces",Georgia,serif; font-size:17px; color:var(--s2s-espresso,#3a2e26); }}
  .s2s-essay {{ margin:0 0 18px; }}
  .s2s-prose {{ font-size:16px; line-height:1.68; color:var(--s2s-ink,#211a16); margin:0 0 12px; }}
  .s2s-grid-2 {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:12px; }}
  .s2s-card {{ background:var(--s2s-page,#f4ede1); border:1px solid var(--s2s-line,#dccfba); border-radius:6px; padding:13px 15px; }}
  .s2s-card-rust {{ border-left:3px solid var(--s2s-rust,#9b4019); }}
  .s2s-card h3 {{ margin:0 0 6px; font-family:"JetBrains Mono",monospace; font-size:11px; text-transform:uppercase; letter-spacing:0.06em; color:var(--s2s-espresso,#3a2e26); }}
  .s2s-card p {{ margin:0; font-size:14px; color:var(--s2s-ink,#211a16); }}
  .s2s-proof {{ margin-top:14px; padding:10px 14px; background:var(--s2s-sand,#ece4d5); border-radius:4px; font-size:13.5px; color:var(--s2s-espresso,#3a2e26); }}
  .s2s-takeaway {{ margin-top:10px; padding:11px 14px; background:var(--s2s-espresso,#3a2e26); color:var(--s2s-paper,#fbf8f2); border-radius:4px; font-size:14px; }}
  .s2s-takeaway strong {{ color:var(--s2s-peach,#e3b98f); }}
  footer {{ margin-top:40px; padding-top:16px; border-top:1px solid var(--s2s-line,#dccfba); font-family:"JetBrains Mono",monospace; font-size:11px; color:var(--s2s-muted,#54493f); }}
  @media print {{ body {{ background:#ffffff; }} .s2s-chapter {{ break-inside:avoid; }} }}
</style>
</head>
<body>
<div class="s2s-wrap">
  <nav class="s2s-topbar" aria-label="Primary">
    <span>FIRST-PRINCIPLES WHITEPAPER</span>
    <div class="s2s-topbar-links">
      <a href="index.html">Home</a>
      <a href="whitepaper.html" aria-current="page">Whitepaper</a>
      <a href="deck.html">Keynote Deck</a>
      <a href="landscape-deck.html">Market &amp; Startup Deck</a>
      <a href="atlas.html">Atlas</a>
    </div>
  </nav>
  <header class="s2s-hero">
    <div class="s2s-kicker">PLAIN-ENGLISH GUIDE</div>
    <h1>{html.escape(doc_title)}</h1>
    <p class="s2s-sub"><em>{html.escape(doc_meta or "Plain-English guide written for curious readers with zero computer background, grounded in verified local measurements.")}</em></p>
  </header>
  {plate_html}
  <section style="margin:24px 0;">{build_limit_svg(labs)}</section>
  {"".join(sec_blocks)}
  <footer>review_status: "draft_awaiting_meaning_review" · claims_allowed: false</footer>
</div>
</body>
</html>"""
    (SITE_DIR / "whitepaper.html").write_text(out, encoding="utf-8")


def render_deck(doc_title, doc_meta, sections, plates, labs):
    slides = []
    cover_img = (
        f'<img src="{html.escape(plates[0][0])}" alt="{html.escape(plates[0][1])}" class="s2s-cover-img"/>'
        if plates
        else ""
    )
    slides.append(
        f'<section class="slide active" data-title="Cover">'
        f'<div class="slide-kicker">KEYNOTE DECK</div>'
        f'<h1 class="cover-title">{html.escape(doc_title)}</h1>'
        f'<p class="slide-sub"><em>{html.escape(doc_meta or (sections[0]["sub"] if sections else ""))}</em></p>'
        f'{cover_img}'
        f'<div class="slide-takeaway"><strong>Core Takeaway:</strong> Writing code is now cheap. Measuring real hardware and locking tests in a separate room decides what actually works.</div>'
        f'</section>'
    )
    for s in sections:
        f = s["fields"]
        note = f.get("Speaker note", "")
        slides.append(
            f'<section class="slide" data-title="{html.escape(s["head"])}">'
            f'<div class="slide-kicker">{html.escape(TOPIC_KICKERS.get(s["num"], "FIRST PRINCIPLES"))}</div>'
            f'<h2>{html.escape(s["head"])}</h2>'
            f'<p class="slide-sub"><em>{html.escape(s["sub"])}</em></p>'
            f'<div class="why-strip"><span class="why-tag">WHY-QUESTION</span> {html.escape(f.get("Why-Question", ""))}</div>'
            f'<div class="slide-grid">'
            f'<div class="s-box"><h3>What Happens</h3><p>{html.escape(f.get("What happens", ""))}</p></div>'
            f'<div class="s-box"><h3>Why It Works</h3><p>{html.escape(f.get("Why it works", ""))}</p></div>'
            f'<div class="s-box s-box-rust"><h3>Why It Breaks</h3><p>{html.escape(f.get("Why it breaks", ""))}</p></div>'
            f'<div class="s-box"><h3>How To Prove It Wrong</h3><p>{html.escape(f.get("How to prove it wrong", ""))}</p></div>'
            f'</div>'
            f'<div class="slide-proof"><strong>Verified Proof:</strong> {html.escape(f.get("Verified proof", ""))}</div>'
            f'<div class="slide-takeaway"><strong>Takeaway:</strong> {html.escape(f.get("Takeaway", ""))}</div>'
            f'<div class="speaker-note"><strong>Presenter Note:</strong> {html.escape(note)}</div>'
            f'</section>'
        )
    slides.append(
        f'<section class="slide" data-title="Core Physical Mechanism">'
        f'<div class="slide-kicker">CORE PHYSICAL MECHANISM</div>'
        f'<h2>Where Computer Time Actually Goes &amp; How Checked Loops Fix It</h2>'
        f'<p class="slide-sub"><em>Most delays come from moving data and waiting in lines, so real gains require small edits tested in a separate locked room.</em></p>'
        f'<div style="margin:12px 0;">{build_limit_svg(labs)}</div>'
        f'<div class="slide-takeaway"><strong>Takeaway:</strong> Measure the real physical bottleneck first before buying bigger hardware or writing more code.</div>'
        f'</section>'
    )
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(doc_title)} — Keynote Deck</title>
<link rel="stylesheet" href="s2s/kit/s2s-tokens.css"/>
<style>
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--s2s-page,#f4ede1); color:var(--s2s-ink,#211a16); font-family:"Inter Tight",system-ui,sans-serif; overflow-x:hidden; }}
  .deck-bar {{ display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; padding:12px 24px; background:var(--s2s-espresso,#3a2e26); color:var(--s2s-paper,#fbf8f2); font-family:"JetBrains Mono",monospace; font-size:12px; }}
  .deck-controls {{ display:flex; gap:8px; flex-wrap:wrap; align-items:center; }}
  .deck-nav-links {{ display:flex; gap:12px; flex-wrap:wrap; align-items:center; margin-left:8px; padding-left:12px; border-left:1px solid rgba(251,248,242,0.22); }}
  .deck-bar button {{ background:var(--s2s-rust,#9b4019); color:#fbf8f2; border:none; border-radius:4px; padding:6px 12px; font-family:"JetBrains Mono",monospace; font-size:11px; cursor:pointer; }}
  .deck-bar a {{ color:#ece4d5; text-decoration:none; font-family:"JetBrains Mono",monospace; font-size:11px; font-weight:500; }}
  .deck-bar a:hover {{ color:#fbf8f2; text-decoration:underline; text-underline-offset:4px; }}
  .deck-bar a[aria-current="page"] {{ color:#e3b98f; font-weight:700; text-decoration:underline; text-underline-offset:4px; }}
  .deck-stage {{ max-width:1120px; margin:20px auto 16px; padding:0 20px; }}
  .slide {{ display:none; background:var(--s2s-paper,#fbf8f2); border:1px solid var(--s2s-line,#dccfba); border-radius:10px; padding:30px 34px; min-height:610px; box-shadow:0 10px 28px rgba(58,46,38,0.08); }}
  .slide.active {{ display:block; }}
  .slide-kicker {{ font-family:"JetBrains Mono",monospace; font-size:11px; letter-spacing:0.08em; color:var(--s2s-rust,#9b4019); margin-bottom:8px; }}
  .cover-title {{ font-family:"Fraunces",Georgia,serif; font-size:clamp(30px,4vw,46px); line-height:1.12; margin:10px 0 12px; color:var(--s2s-espresso,#3a2e26); }}
  .slide h2 {{ font-family:"Fraunces",Georgia,serif; font-size:clamp(22px,2.7vw,31px); line-height:1.18; margin:4px 0 8px; color:var(--s2s-espresso,#3a2e26); }}
  .slide-sub {{ font-family:"Fraunces",Georgia,serif; font-size:17px; color:var(--s2s-muted,#54493f); margin:0 0 14px; }}
  .s2s-cover-img {{ width:100%; max-height:290px; object-fit:cover; border-radius:8px; border:1px solid var(--s2s-line,#dccfba); margin:14px 0; }}
  .why-strip {{ background:var(--s2s-sand,#ece4d5); border-left:4px solid var(--s2s-rust,#9b4019); padding:10px 14px; border-radius:0 6px 6px 0; margin-bottom:14px; font-family:"Fraunces",Georgia,serif; font-size:16px; color:var(--s2s-espresso,#3a2e26); }}
  .why-tag {{ font-family:"JetBrains Mono",monospace; font-size:10px; color:var(--s2s-rust,#9b4019); margin-right:8px; font-weight:500; }}
  .slide-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:12px; }}
  .s-box {{ background:var(--s2s-page,#f4ede1); border:1px solid var(--s2s-line,#dccfba); border-radius:6px; padding:12px 14px; }}
  .s-box-rust {{ border-left:3px solid var(--s2s-rust,#9b4019); }}
  .s-box h3 {{ margin:0 0 5px; font-family:"JetBrains Mono",monospace; font-size:11px; text-transform:uppercase; color:var(--s2s-espresso,#3a2e26); }}
  .s-box p {{ margin:0; font-size:14px; line-height:1.45; }}
  .slide-proof {{ margin-top:12px; padding:9px 14px; background:var(--s2s-sand,#ece4d5); border-radius:4px; font-size:13px; color:var(--s2s-espresso,#3a2e26); }}
  .slide-takeaway {{ margin-top:10px; padding:11px 15px; background:var(--s2s-espresso,#3a2e26); color:var(--s2s-paper,#fbf8f2); border-radius:4px; font-size:14px; line-height:1.45; }}
  .slide-takeaway strong {{ color:var(--s2s-peach,#e3b98f); }}
  .speaker-note {{ display:none; margin-top:10px; padding:10px 14px; border:1px dashed var(--s2s-rust,#9b4019); border-radius:4px; font-size:13px; color:var(--s2s-muted,#54493f); background:var(--s2s-page,#f4ede1); }}
  body.show-notes .speaker-note {{ display:block; }}
  .deck-colophon {{ max-width:1120px; margin:12px auto 32px; padding:12px 20px 0; border-top:1px solid var(--s2s-line,#dccfba); font-family:"JetBrains Mono",monospace; font-size:11px; color:var(--s2s-muted,#54493f); }}
  @media print {{ .deck-bar {{ display:none; }} .slide {{ display:block !important; page-break-after:always; box-shadow:none; margin-bottom:16px; }} }}
</style>
</head>
<body>
<div class="deck-bar">
  <span id="counter">AI for Systems · Overview</span>
  <div class="deck-controls">
    <button onclick="go(-1)">Prev</button>
    <button onclick="go(1)">Next</button>
    <button onclick="document.body.classList.toggle('show-notes')">Notes (N)</button>
    <nav class="deck-nav-links" aria-label="Primary">
      <a href="index.html">Home</a>
      <a href="whitepaper.html">Whitepaper</a>
      <a href="deck.html" aria-current="page">Keynote Deck</a>
      <a href="landscape-deck.html">Market &amp; Startup Deck</a>
      <a href="atlas.html">Atlas</a>
    </nav>
  </div>
</div>
<main class="deck-stage">{"".join(slides)}</main>
<footer class="deck-colophon">review_status: "draft_awaiting_meaning_review" · claims_allowed: false</footer>
<script>
  const slides = Array.from(document.querySelectorAll('.slide'));
  let cur = 0;
  function show(i) {{
    cur = Math.max(0, Math.min(slides.length - 1, i));
    slides.forEach((s, idx) => s.classList.toggle('active', idx === cur));
    const title = slides[cur].getAttribute('data-title') || 'Overview';
    document.getElementById('counter').textContent = 'AI for Systems · ' + title;
  }}
  function go(d) {{ show(cur + d); }}
  document.addEventListener('keydown', e => {{
    if (e.key === 'ArrowRight' || e.key === ' ') {{ e.preventDefault(); go(1); }}
    if (e.key === 'ArrowLeft') {{ e.preventDefault(); go(-1); }}
    if (e.key === 'n' || e.key === 'N') {{ document.body.classList.toggle('show-notes'); }}
  }});
</script>
</body>
</html>"""
    (SITE_DIR / "deck.html").write_text(out, encoding="utf-8")


def render_derived_markdown(doc_title, doc_meta, sections):
    wp_dir = REPO_DIR / "whitepaper"
    sl_dir = REPO_DIR / "slides"
    wp_dir.mkdir(parents=True, exist_ok=True)
    sl_dir.mkdir(parents=True, exist_ok=True)
    frontmatter = [
        "---",
        'review_status: "draft_awaiting_meaning_review"',
        "claims_allowed: false",
        "---",
        "",
    ]

    wp_lines = frontmatter + [f"# {doc_title} — Whitepaper", ""]
    if doc_meta:
        wp_lines.extend([f"> {doc_meta}", ""])
    wp_lines.extend(["---", ""])
    for s in sections:
        f = s["fields"]
        wp_lines.extend([
            f"## {s['head']}",
            "",
            f"*{s['sub']}*",
            "",
            f"**Why-Question:** {f.get('Why-Question', '')}",
            "",
        ])
        for p in s["paragraphs"]:
            wp_lines.extend([p, ""])
        wp_lines.extend([
            f"- **What happens:** {f.get('What happens', '')}",
            f"- **Why it works:** {f.get('Why it works', '')}",
            f"- **Why it breaks:** {f.get('Why it breaks', '')}",
            f"- **How to prove it wrong:** {f.get('How to prove it wrong', '')}",
            f"- **Verified proof:** {f.get('Verified proof', '')}",
            f"- **Takeaway:** {f.get('Takeaway', '')}",
            "",
        ])
    (wp_dir / f"{SLUG}-whitepaper.md").write_text("\n".join(wp_lines), encoding="utf-8")

    sl_lines = frontmatter + [f"# {doc_title} — Keynote Slide Deck", ""]
    if doc_meta:
        sl_lines.extend([f"> {doc_meta}", ""])
    sl_lines.extend([
        "---",
        "",
        f"## {doc_title}",
        "",
        f"*{doc_meta or (sections[0]['sub'] if sections else '')}*",
        "",
        f"<!-- Speaker Notes: {sections[0]['fields'].get('Speaker note', '') if sections else ''} -->",
        "",
    ])
    for idx, s in enumerate(sections, 2):
        f = s["fields"]
        sl_lines.extend([
            "---",
            "",
            f"## {s['head']}",
            "",
            f"*{s['sub']}*",
            "",
            f"**Why-Question:** {f.get('Why-Question', '')}",
            "",
            f"- **What happens:** {f.get('What happens', '')}",
            f"- **Why it works:** {f.get('Why it works', '')}",
            f"- **Why it breaks:** {f.get('Why it breaks', '')}",
            f"- **How to prove it wrong:** {f.get('How to prove it wrong', '')}",
            f"- **Verified proof:** {f.get('Verified proof', '')}",
            f"- **Takeaway:** {f.get('Takeaway', '')}",
            "",
            f"<!-- Speaker Notes: {f.get('Speaker note', '')} -->",
            "",
        ])
    (sl_dir / f"{SLUG}-keynote-deck.md").write_text("\n".join(sl_lines), encoding="utf-8")



def render_landing_page(doc_title, doc_meta, sections, plates, labs):
    plate_cards = []
    for path, caption in plates:
        plate_cards.append(
            f'<figure class="s2s-plate"><img src="{html.escape(path)}" alt="{html.escape(caption)}" loading="eager"/>'
            f'<figcaption>{html.escape(caption)}</figcaption></figure>'
        )
    plates_block = f'<section class="s2s-plates-grid">{"".join(plate_cards)}</section>' if plate_cards else ""

    primer = sections[0] if sections else {"head": "", "sub": "", "paragraphs": [], "fields": {}}
    primer_prose = "".join(f"<p>{html.escape(p)}</p>" for p in primer.get("paragraphs", []))

    chapter_cards = []
    for s in sections:
        f = s["fields"]
        chapter_cards.append(
            f'<a class="s2s-mod-card" href="whitepaper.html#sec-{s["num"]}">'
            f'<div class="s2s-kicker">{html.escape(SHORT_KICKERS.get(s["num"], "FIRST PRINCIPLES"))}</div>'
            f'<h3>{html.escape(s["head"])}</h3>'
            f'<p class="s2s-mod-why">{html.escape(f.get("Why-Question", ""))}</p>'
            f'<p class="s2s-mod-take"><strong>Takeaway:</strong> {html.escape(f.get("Takeaway", ""))}</p>'
            f'</a>'
        )

    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(doc_title)}</title>
<link rel="stylesheet" href="s2s/kit/s2s-tokens.css"/>
<style>
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--s2s-page,#f4ede1); color:var(--s2s-ink,#211a16); font-family:"Inter Tight",system-ui,sans-serif; line-height:1.58; overflow-x:hidden; }}
  .s2s-wrap {{ max-width:1080px; margin:0 auto; padding:32px 24px 64px; }}
  .s2s-nav {{ display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; padding-bottom:14px; border-bottom:1px solid var(--s2s-line,#dccfba); font-family:"JetBrains Mono",monospace; font-size:12px; color:var(--s2s-muted,#54493f); }}
  .s2s-nav-links {{ display:flex; flex-wrap:wrap; gap:14px; align-items:center; }}
  .s2s-nav a {{ color:var(--s2s-rust,#9b4019); text-decoration:none; font-weight:500; }}
  .s2s-nav a[aria-current="page"] {{ color:var(--s2s-espresso,#3a2e26); font-weight:700; text-decoration:underline; text-underline-offset:4px; }}
  .s2s-hero {{ padding:34px 0 26px; border-bottom:2px solid var(--s2s-espresso,#3a2e26); }}
  .s2s-kicker {{ font-family:"JetBrains Mono",monospace; font-size:11px; letter-spacing:0.08em; text-transform:uppercase; color:var(--s2s-rust,#9b4019); font-weight:500; }}
  .s2s-hero h1 {{ font-family:"Fraunces",Georgia,serif; font-size:clamp(30px,4.5vw,48px); line-height:1.1; margin:10px 0 12px; color:var(--s2s-espresso,#3a2e26); }}
  .s2s-sub {{ font-family:"Fraunces",Georgia,serif; font-size:19px; color:var(--s2s-muted,#54493f); margin:0 0 20px; max-width:820px; }}
  .s2s-actions {{ display:flex; flex-wrap:wrap; gap:10px; margin-bottom:16px; }}
  .s2s-btn {{ display:inline-block; padding:10px 18px; border-radius:6px; font-family:"JetBrains Mono",monospace; font-size:12px; text-decoration:none; font-weight:500; }}
  .s2s-btn-primary {{ background:var(--s2s-rust,#9b4019); color:#fbf8f2; }}
  .s2s-btn-dark {{ background:var(--s2s-espresso,#3a2e26); color:#fbf8f2; }}
  .s2s-btn-soft {{ background:var(--s2s-sand,#ece4d5); color:var(--s2s-espresso,#3a2e26); border:1px solid var(--s2s-line,#dccfba); }}
  .s2s-meta-strip {{ display:flex; flex-wrap:wrap; gap:10px; font-family:"JetBrains Mono",monospace; font-size:11px; color:var(--s2s-muted,#54493f); }}
  .s2s-pill {{ background:var(--s2s-sand,#ece4d5); border:1px solid var(--s2s-line,#dccfba); padding:4px 10px; border-radius:4px; }}
  .s2s-primer {{ background:var(--s2s-paper,#fbf8f2); border:1px solid var(--s2s-line,#dccfba); border-left:4px solid var(--s2s-rust,#9b4019); border-radius:8px; padding:22px 26px; margin:26px 0; }}
  .s2s-primer h2 {{ font-family:"Fraunces",Georgia,serif; font-size:23px; margin:6px 0 10px; color:var(--s2s-espresso,#3a2e26); }}
  .s2s-primer p {{ margin:0 0 10px; font-size:15.5px; }}
  .s2s-plates-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:16px; margin:24px 0; }}
  .s2s-plate {{ margin:0; background:var(--s2s-paper,#fbf8f2); border:1px solid var(--s2s-line,#dccfba); border-radius:6px; padding:10px; }}
  .s2s-plate img {{ width:100%; height:180px; object-fit:cover; border-radius:4px; display:block; }}
  .s2s-plate figcaption {{ font-size:12.5px; line-height:1.42; color:var(--s2s-muted,#54493f); margin-top:8px; }}
  .s2s-mod-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:14px; margin:20px 0; }}
  .s2s-mod-card {{ display:block; text-decoration:none; color:inherit; background:var(--s2s-paper,#fbf8f2); border:1px solid var(--s2s-line,#dccfba); border-radius:8px; padding:18px 20px; transition:border-color 0.15s ease; }}
  .s2s-mod-card:hover {{ border-color:var(--s2s-rust,#9b4019); }}
  .s2s-mod-card h3 {{ font-family:"Fraunces",Georgia,serif; font-size:18px; line-height:1.25; margin:6px 0 8px; color:var(--s2s-espresso,#3a2e26); }}
  .s2s-mod-why {{ font-size:13.5px; color:var(--s2s-muted,#54493f); margin:0 0 8px; }}
  .s2s-mod-take {{ font-size:13px; color:var(--s2s-ink,#211a16); margin:0; padding-top:8px; border-top:1px solid var(--s2s-line,#dccfba); }}
  footer {{ margin-top:40px; padding-top:16px; border-top:1px solid var(--s2s-line,#dccfba); font-family:"JetBrains Mono",monospace; font-size:11px; color:var(--s2s-muted,#54493f); }}
</style>
</head>
<body>
<div class="s2s-wrap">
  <nav class="s2s-nav" aria-label="Primary">
    <span>PLAIN-ENGLISH GUIDE</span>
    <div class="s2s-nav-links">
      <a href="index.html" aria-current="page">Home</a>
      <a href="whitepaper.html">Whitepaper</a>
      <a href="deck.html">Keynote Deck</a>
      <a href="landscape-deck.html">Market &amp; Startup Deck</a>
      <a href="atlas.html">Atlas</a>
    </div>
  </nav>
  <header class="s2s-hero">
    <div class="s2s-kicker">FIRST PRINCIPLES</div>
    <h1>{html.escape(doc_title)}</h1>
    <p class="s2s-sub"><em>{html.escape(doc_meta or primer.get("sub", ""))}</em></p>
    <div class="s2s-actions">
      <a class="s2s-btn s2s-btn-primary" href="whitepaper.html">Read Full Whitepaper</a>
      <a class="s2s-btn s2s-btn-dark" href="deck.html">Open Keynote Deck (Press N for Notes)</a>
      <a class="s2s-btn s2s-btn-soft" href="landscape-deck.html">Market &amp; Startup Deck</a>
    </div>
  </header>
  <section class="s2s-primer">
    <div class="s2s-kicker">START HERE</div>
    <h2>{html.escape(primer.get("head", ""))}</h2>
    {primer_prose}
  </section>
  {plates_block}
  <section style="margin-top:28px;">
    <div class="s2s-kicker">ALL CHAPTERS · CLICK ANY CARD TO READ</div>
    <div class="s2s-mod-grid">{"".join(chapter_cards)}</div>
  </section>
  <footer>review_status: "draft_awaiting_meaning_review" · claims_allowed: false</footer>
</div>
</body>
</html>"""
    (SITE_DIR / "index.html").write_text(out, encoding="utf-8")

def main():
    doc_title, doc_meta, sections = parse_canonical_md(MD_PATH)
    labs = []
    if LABS_PATH.exists():
        ld = json.load(open(LABS_PATH, encoding="utf-8"))
        labs = ld.get("labs", []) if isinstance(ld, dict) else (ld if isinstance(ld, list) else [])
    plates = find_plates()
    render_whitepaper(doc_title, doc_meta, sections, plates, labs)
    render_deck(doc_title, doc_meta, sections, plates, labs)
    render_derived_markdown(doc_title, doc_meta, sections)
    render_landing_page(doc_title, doc_meta, sections, plates, labs)
    print(f"[{REPO_DIR.name}] Rendered narrative whitepaper, deck with speaker notes, and formatted .md views ({len(sections)} chapters)")


if __name__ == "__main__":
    main()
