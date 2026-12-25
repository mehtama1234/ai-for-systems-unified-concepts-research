"""House-style artwork for each topic of the course: one illustration and one icon per week, plus the home page.

Reused or adapted from the course kit (kit/scenes.py builders, kit/scenes/board/*, kit/glyphs/more/*);
two scenes (weeks 4 and 8) are new, drawn with the kit's own sheet parts (Sheet, person, callout, ground).
Every drawing keeps one rust mark: the thing in focus. Drawings carry no numbers and are labelled Illustrative.
"""
from __future__ import annotations
import re, sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[1] / "kit"
sys.path.insert(0, str(KIT))
import scenes as S  # noqa: E402

RUST_RE = re.compile(r"#9a4a22", re.I)


def one_rust(svg: str, keep: int | None) -> str:
    """Turn every rust colour into the warm tan, except the keep-th use (0-based), so one rust mark stays."""
    k = [-1]

    def sub(m):
        k[0] += 1
        return m.group(0) if k[0] == keep else S.TAN
    return RUST_RE.sub(sub, svg)


def rust_rect(svg: str, x, y) -> str:
    """Make the outline of the callout box at (x, y) rust: the focus of an adapted builder scene."""
    return re.sub(rf'(<rect x="{x}" y="{y}" width="\d+" height="\d+" fill="{S.PAPER}" stroke=")[^"]+(")', rf"\g<1>{S.RUST}\g<2>", svg, count=1)


def glyph_at(name, x, y, w):
    g = one_rust((KIT / "glyphs" / "more" / f"{name}.svg").read_text().strip(), None)
    return g.replace("<svg ", f'<svg x="{x}" y="{y}" width="{w}" height="{round(w * 110 / 160)}" ', 1)


def pipeline(uid, title, no, stages, focus):
    """The kit's pipeline scene with our own five stages; only the focus stage's callout keeps rust."""
    sc = S.pipeline(stages=stages, uid=uid, title=title, no=no)
    xs = [60, 290, 520, 760, 950]
    svg = rust_rect(one_rust(sc.svg, None), xs[focus], 78)
    svg = re.sub(rf'(<text[^>]*fill=")[^"]+(">{focus + 1} · )', rf"\g<1>{S.RUST}\g<2>", svg, count=1)
    sc.svg = svg
    return sc

# ------------------------------------------------------------------------------------------- new scenes


def guarded_service(uid="w4-guard"):
    """Week 4 (new): traffic comes in, the AI proposes a setting, a guard caps it, the servers answer in time."""
    s = S.Sheet(uid, "An AI tunes a live service; a guard caps every setting", no="W4", kind="Control")
    gy = 470; s.ground(gy)
    # incoming requests: a stream of small cards from the left
    for i in range(7):
        s.add(f'<rect x="{40 + i * 26}" y="{gy - 120 - (i % 3) * 14}" width="20" height="14" fill="{S.PEACH if i % 2 else S.TAN}" stroke="{S.INK}" stroke-width="1.5"/>')
    s.arrow(f"M230 {gy - 115}H300", "i", 2)
    # the AI box
    s.add(f'<g stroke="{S.INK}" stroke-width="2"><rect x="300" y="{gy - 200}" width="170" height="150" rx="6" fill="{S.ESP}"/>'
          f'<rect x="318" y="{gy - 182}" width="134" height="60" rx="3" fill="{S.PAPER}"/><path d="M330 {gy - 140}l24-18 20 10 22-24 26 16" fill="none" stroke="{S.MUTE}" stroke-width="3"/></g>')
    s.text(385, gy - 86, "AI", "head", anchor="middle", fill=S.PAPER)
    s.arrow(f"M470 {gy - 125}H540", "i", 2)
    # the guard: a gate with a cap bar, the one rust mark
    s.add(f'<g stroke="{S.INK}" stroke-width="2"><rect x="540" y="{gy - 230}" width="26" height="230" fill="{S.SAND}"/><rect x="664" y="{gy - 230}" width="26" height="230" fill="{S.SAND}"/>'
          f'<rect x="540" y="{gy - 244}" width="150" height="18" fill="{S.RUST}"/><path d="M566 {gy - 125}H664" stroke-dasharray="6 5"/></g>')
    s.arrow(f"M690 {gy - 125}H770", "i", 2)
    # the servers
    for i in range(3):
        s.add(glyph_at("server-racks", 770 + i * 120, gy - 160, 150))
    s.person(1130, gy, 1.15, face=-1, arm=(36, -70))
    s.callout(40, 70, 230, "1 · traffic arrives", ["requests come in bursts", "nobody can plan for"], to=(120, gy - 140))
    s.callout(300, 70, 220, "2 · the AI proposes", ["a new setting for", "the service"], to=(385, gy - 200))
    s.callout(560, 70, 270, "3 · the guard caps it", ["a fixed rule keeps the worst", "wait under the set limit"], to=(615, gy - 244), rust=True)
    s.callout(880, 70, 280, "4 · the servers answer", ["the person on duty watches", "the worst wait, not the average"], to=(920, gy - 160))
    s.key += [(1, "Traffic arrives", "requests come in bursts nobody can plan for"), (2, "The AI proposes", "a new setting for the service"),
              (3, "The guard caps it", "a fixed rule keeps the worst wait under the set limit"), (4, "The servers answer", "the person on duty watches the worst wait")]
    return s.done("An AI proposes settings for a live service; a fixed guard caps each setting before it reaches the servers.")


def fallback_watchdog(uid="w8-fall"):
    """Week 8 (new): an AI change goes live, a watchdog reads the queue, and the old rule takes over in seconds."""
    s = S.Sheet(uid, "Who may change a live system, and how it falls back", no="W8", kind="Control")
    gy = 470; s.ground(gy)
    # authority steps on the left: four rising blocks
    for i in range(4):
        h = 50 + i * 40
        s.add(f'<rect x="{50 + i * 62}" y="{gy - h}" width="56" height="{h}" fill="{S.PAPER if i < 3 else S.PEACH}" stroke="{S.INK}" stroke-width="2"/>')
        s.text(78 + i * 62, gy - h + 28, f"L{i + 1}", "lab", anchor="middle")
    s.person(330, gy, 1.1, arm=(30, -60))
    # the live system: racks, with a queue in front
    for i in range(2):
        s.add(glyph_at("server-racks", 560 + i * 130, gy - 160, 150))
    for i in range(6):
        s.add(f'<rect x="{430 + i * 20}" y="{gy - 40}" width="16" height="30" fill="{S.TAN}" stroke="{S.INK}" stroke-width="1.5"/>')
    # the watchdog: a dial on a post, the one rust mark
    s.add(f'<g stroke="{S.INK}" stroke-width="2"><path d="M950 {gy}V330" stroke-width="5"/><circle cx="950" cy="290" r="48" fill="{S.PAPER}"/>'
          f'<path d="M950 300L974 270" stroke="{S.RUST}" stroke-width="5" stroke-linecap="round"/><circle cx="950" cy="300" r="6" fill="{S.INK}"/></g>')
    # the old rule, kept ready: a dashed box with a return arrow
    s.add(f'<rect x="1040" y="{gy - 150}" width="120" height="110" fill="{S.SAND}" stroke="{S.INK}" stroke-width="2" stroke-dasharray="6 5"/>')
    s.text(1100, gy - 90, "old rule", "lab", anchor="middle")
    s.arrow(f"M1040 {gy - 60}C 960 {gy - 20}, 860 {gy - 20}, 800 {gy - 60}", "i", 2)
    s.callout(40, 70, 260, "1 · steps of authority", ["each step lets the AI", "change a bit more"], to=(220, gy - 170))
    s.callout(330, 70, 250, "2 · a change goes live", ["the AI's new rule runs", "on real requests"], to=(640, gy - 160))
    s.callout(620, 70, 270, "3 · the watchdog reads", ["a program checks the queue", "and acts in seconds"], to=(950, 242), rust=True)
    s.callout(920, 70, 250, "4 · the old rule returns", ["kept ready, it takes", "over when checks fail"], to=(1100, gy - 150))
    s.key += [(1, "Steps of authority", "each step lets the AI change a bit more"), (2, "A change goes live", "the AI's new rule runs on real requests"),
              (3, "The watchdog reads", "a program checks the queue and acts in seconds"), (4, "The old rule returns", "kept ready, it takes over when checks fail")]
    return s.done("Authority steps, a live change, a watchdog that reads the queue, and the old rule that takes over.")

# ------------------------------------------------------------------------------------------- per topic


# ------------------------------------------------------------------------------------------- drawing parts
# Small parts drawn in the kit's sheet hand: flat fills, 2-unit ink outlines, the boards' hex values only.
G = 470  # the ground line on every sheet
INK, MUTE, ESP, PAPER, PAGE, SAND, TAUPE, PEACH, TAN, RUST = S.INK, S.MUTE, S.ESP, S.PAPER, S.PAGE, S.SAND, S.TAUPE, S.PEACH, S.TAN, S.RUST


def desk(s, x, w, h=72):
    s.add(f'<path d="M{x + 12} {G - h}V{G}M{x + w - 12} {G - h}V{G}" stroke="{INK}" stroke-width="4"/>'
          f'<rect x="{x}" y="{G - h - 8}" width="{w}" height="10" rx="2" fill="{TAN}" stroke="{INK}" stroke-width="2"/>')
    return G - h - 8


def screen(s, x, y, w, h, rows, stroke=INK, size=15, base=True):
    """A laptop: paper screen with lines of text, standing on a taupe base whose bottom is y + h."""
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h - 10}" rx="4" fill="{PAPER}" stroke="{stroke}" stroke-width="{2.5 if stroke == RUST else 2}"/>')
    if base:
        s.add(f'<path d="M{x - 10} {y + h}L{x} {y + h - 10}H{x + w}L{x + w + 10} {y + h}z" fill="{TAUPE}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    for i, r in enumerate(rows):
        s.text(x + 12, y + 26 + i * 21, r, "body", size=size, fill=INK if i == 0 else MUTE)


def bubble(s, x, y, w, rows, tail="left", stroke=INK, fill=PAPER):
    h = 18 + 21 * len(rows)
    tx = x + 26 if tail == "left" else x + w - 26
    s.add(f'<path d="M{tx - 10} {y + h - 1}L{tx + (-14 if tail == "left" else 14)} {y + h + 16}L{tx + 10} {y + h - 1}" fill="{fill}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>'
          f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="{2.5 if stroke == RUST else 2}"/>'
          f'<path d="M{tx - 9} {y + h - 1}H{tx + 9}" stroke="{fill}" stroke-width="3"/>')
    for i, r in enumerate(rows):
        s.text(x + 14, y + 26 + i * 21, r, "body", size=15, fill=INK)


def rack(s, x, w=64, h=190, y0=None):
    y = (y0 or G) - h
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{ESP}" stroke="{INK}" stroke-width="2"/>')
    for k in range(1, h // 20):
        yy = y + k * 20
        s.add(f'<path d="M{x + 8} {yy}H{x + w - 20}" stroke="{PAGE}" stroke-width="2"/><circle cx="{x + w - 11}" cy="{yy}" r="3" fill="{PEACH}"/>')


def doc(s, x, y, w=70, h=88, rows=4, stroke=INK, fill=PAPER, rot=0):
    r = f' transform="rotate({rot} {x + w / 2} {y + h / 2})"' if rot else ""
    lines = "".join(f'<path d="M{x + 10} {y + 18 + k * 15}H{x + w - (10 if k < rows - 1 else 28)}" stroke="{MUTE}" stroke-width="2"/>' for k in range(rows))
    s.add(f'<g{r}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="{2.5 if stroke == RUST else 2}"/>{lines}</g>')


def network(s, x, y, w, h, stroke=INK):
    cols = [3, 4, 4, 2]
    pts = [[(x + w * c / (len(cols) - 1), y + h * (r + 1) / (n + 1)) for r in range(n)] for c, n in enumerate(cols)]
    for a, b in zip(pts, pts[1:]):
        for p in a:
            for q in b:
                s.add(f'<path d="M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}" stroke="{MUTE}" stroke-width="1.2"/>')
    for col in pts:
        for p in col:
            s.add(f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="9" fill="{PEACH}" stroke="{stroke}" stroke-width="2"/>')


def gate(s, x, w=110, h=230, stroke=INK):
    """An inspection arch over a belt: two posts, a beam, and a dashed scan line."""
    sw = 4 if stroke == RUST else 2.5
    s.add(f'<rect x="{x}" y="{G - h}" width="18" height="{h}" fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>'
          f'<rect x="{x + w - 18}" y="{G - h}" width="18" height="{h}" fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>'
          f'<rect x="{x - 6}" y="{G - h - 20}" width="{w + 12}" height="22" rx="3" fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>'
          f'<path d="M{x + 18} {G - h + 30}H{x + w - 18}M{x + 18} {G - h + 70}H{x + w - 18}" stroke="{stroke}" stroke-width="2" stroke-dasharray="8 6"/>')


def belt(s, x0, x1, y):
    s.add(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="16" rx="8" fill="{TAUPE}" stroke="{INK}" stroke-width="2"/>')
    for xx in range(int(x0) + 16, int(x1) - 8, 34):
        s.add(f'<circle cx="{xx}" cy="{y + 8}" r="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    s.add(f'<path d="M{x0 + 20} {y + 16}V{G}M{x1 - 20} {y + 16}V{G}" stroke="{INK}" stroke-width="4"/>')


def card(s, x, y, txt, w=None, stroke=INK, fill=PAPER):
    w = w or 18 + 8 * len(txt)
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    s.text(x + 9, y + 23, txt, "lab", size=15)


def console(s, x, w=130, h=150, face=True):
    """The model: an espresso cabinet with a paper screen showing a plain face of two dots and a line."""
    y = G - h
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{ESP}" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="58" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    if face:
        cx = x + w / 2
        s.add(f'<circle cx="{cx - 18}" cy="{y + 40}" r="5" fill="{INK}"/><circle cx="{cx + 18}" cy="{y + 40}" r="5" fill="{INK}"/>'
              f'<path d="M{cx - 16} {y + 58}H{cx + 16}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    for k in range(3):
        s.add(f'<path d="M{x + 18} {y + 96 + k * 16}H{x + w - 18}" stroke="{PAGE}" stroke-width="2"/>')


def pylon(s, x, h=210):
    t = G - h
    s.add(f'<path d="M{x - 32} {G}L{x - 7} {t}H{x + 7}L{x + 32} {G}M{x - 26} {G - 40}L{x + 22} {t + 90}M{x + 26} {G - 40}L{x - 22} {t + 90}'
          f'M{x - 18} {t + 90}L{x + 12} {t + 40}M{x + 18} {t + 90}L{x - 12} {t + 40}M{x - 46} {t + 18}H{x + 46}M{x - 36} {t + 52}H{x + 36}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
    return [(x - 44, t + 22), (x + 44, t + 22), (x - 34, t + 56), (x + 34, t + 56)]


def cooling_tower(s, x, h=170, w=110):
    s.add(f'<path d="M{x - w / 2} {G}C{x - w / 4} {G - h * .45} {x - w / 4} {G - h * .7} {x - w * .36} {G - h}H{x + w * .36}C{x + w / 4} {G - h * .7} {x + w / 4} {G - h * .45} {x + w / 2} {G}z" fill="{TAUPE}" stroke="{INK}" stroke-width="2"/>'
          + "".join(f'<circle cx="{x + dx}" cy="{G - h - dy}" r="{r}" fill="{PAPER}" stroke="{MUTE}" stroke-width="1.5"/>' for dx, dy, r in ((-14, 16, 15), (8, 26, 18), (28, 48, 13))))


def house(s, x, w=70, h=60):
    s.add(f'<rect x="{x}" y="{G - h}" width="{w}" height="{h}" fill="{PEACH}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M{x - 8} {G - h}L{x + w / 2} {G - h - 34}L{x + w + 8} {G - h}z" fill="{TAN}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
          f'<rect x="{x + w / 2 - 11}" y="{G - h + 16}" width="22" height="20" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')


def seat(s, x, w=90):
    """A plain chair seen from the side, for a figure that sits."""
    s.add(f'<path d="M{x} {G - 44}H{x + w}M{x + 8} {G - 44}V{G}M{x + w - 8} {G - 44}V{G}M{x + w} {G - 44}V{G - 104}" stroke="{INK}" stroke-width="4" stroke-linecap="round" fill="none"/>')


def flag(s, x, y, stroke=RUST):
    s.add(f'<path d="M{x} {y}V{y - 70}" stroke="{INK}" stroke-width="3"/><path d="M{x} {y - 70}L{x + 40} {y - 58}L{x} {y - 46}z" fill="{stroke}" stroke="{INK}" stroke-width="1.5"/>')


def sheet(uid, title, no):
    s = S.Sheet(uid, title, no=no, kind="Course")
    s.add(f'<rect x="13" y="13" width="1174" height="{G - 13}" fill="{s.pat("grid")}" opacity=".5"/>')
    s.ground(G)
    return s


def callouts(s, items):
    """items: (x, w, title, rows, target point). Boxes sit in the top band, numbered in reading order."""
    for i, (x, w, t, rows, to) in enumerate(items):
        s.callout(x, 66, w, t, rows, to=to, n=i + 1)

LINE_C = S.LINE


def sc_w2():
    s = sheet("w2-fast", "A fast first check in front of a slow exact one", "W2")
    for k in range(5):
        doc(s, 40 + k * 16, G - 150 + k * 10, 74, 96, 4, rot=-4 + 2 * k)
    s.arrow(f"M176 {G - 90}H226", "i", 2)
    console(s, 232, w=120, h=130, face=False)
    s.add(f'<circle cx="292" cy="{G - 99}" r="20" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M292 {G - 99}V{G - 113}M292 {G - 99}L302 {G - 93}" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
          f'<path d="M285 {G - 124}h14" stroke="{INK}" stroke-width="3"/>')
    for k in range(3):
        s.add(f'<rect x="{380 + k * 18}" y="{G - 64 - k * 6}" width="96" height="34" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    card(s, 434, G - 82, "set aside", w=96)
    s.arrow(f"M356 {G - 110}C430 {G - 200} 520 {G - 200} 600 {G - 180}", "m", 2, dash="8 6")
    doc(s, 520, G - 250, 60, 76, 3)
    s.add(f'<rect x="604" y="{G - 230}" width="250" height="230" fill="{PAPER}" stroke="{RUST}" stroke-width="3.5"/>')
    rack(s, 620, w=56, h=200); rack(s, 690, w=56, h=200); rack(s, 760, w=56, h=200)
    s.add(f'<path d="M826 {G - 196}h20l-20 34h20z" fill="{PEACH}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    s.arrow(f"M858 {G - 120}H930", "i", 2)
    t = desk(s, 940, 200)
    doc(s, 980, t - 86, 70, 84, 4)
    s.add(f'<path d="M1000 {t - 40}l12 12 24-26" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    s.person(1160, G, 1.2, face=-1, arm=(34, -40))
    callouts(s, [(40, 250, "Many designs", ["the AI drafts far more", "than can be simulated"], (110, G - 150)),
                 (310, 260, "Fast first check", ["a quick model guesses", "each design's result"], (292, G - 130)),
                 (600, 260, "Slow exact check", ["the full simulator runs", "only the few left"], (730, G - 230)),
                 (890, 290, "Sign-off", ["a person signs only on", "the exact results"], (1015, t - 86))])
    return s.done("A pile of chip designs passes a fast screening machine with a stopwatch; most are set aside; the few left go into the slow exact simulator, a room of racks with an hourglass; a person signs off on the exact results.")


def sc_w5():
    s = sheet("w5-check", "From the costliest code to a change a person reviews", "W5")
    rack(s, 40); rack(s, 112); rack(s, 184, h=160)
    s.add(f'<rect x="270" y="{G - 200}" width="170" height="130" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    for k, hgt in enumerate((92, 58, 22, 14, 10, 8, 6)):
        s.add(f'<rect x="{284 + k * 21}" y="{G - 84 - hgt}" width="14" height="{hgt}" fill="{PEACH if k == 0 else TAUPE}" stroke="{INK}" stroke-width="1.5"/>')
    s.add(f'<path d="M280 {G - 84}H430" stroke="{INK}" stroke-width="2"/>')
    s.arrow(f"M444 {G - 140}H486", "i", 2)
    doc(s, 494, G - 190, 84, 104, 5)
    s.text(500, G - 66, "the change", "lab", size=15)
    belt(s, 600, 900, G - 110)
    doc(s, 620, G - 196, 60, 76, 3, rot=-4)
    gate(s, 720, w=120, h=250, stroke=RUST)
    doc(s, 860, G - 196, 60, 76, 3, rot=3)
    t = desk(s, 930, 220)
    screen(s, 960, t - 110, 160, 110, ["Checked change", "ready to read"])
    s.person(1160, G, 1.2, face=-1, arm=(26, -34))
    callouts(s, [(40, 250, "Profile the fleet", ["a few pieces of code", "use most machine time"], (300, G - 200)),
                 (330, 240, "The AI's change", ["a small edit to that", "costly code"], (536, G - 190)),
                 (610, 270, "Checked by machine", ["build, tests and a speed", "check, before any person"], (780, G - 270)),
                 (900, 290, "A person reviews", ["reads only the changes", "that passed"], (1040, t - 110))])
    return s.done("Server racks and a profile chart show a few costly pieces of code; the AI writes a change; the change rides a belt through a machine check for build, tests and speed; a person reads only the changes that passed.")


def sc_w7():
    s = sheet("w7-weather", "From fresh weather data to the size of a cooling plant", "W7")
    s.add(f'<g transform="translate(110 210) rotate(-20)"><rect x="-18" y="-14" width="36" height="28" fill="{ESP}" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="-72" y="-10" width="48" height="20" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><rect x="24" y="-10" width="48" height="20" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M-48 -10v20M48 -10v20M0 14v16" stroke="{INK}" stroke-width="2"/></g>')
    s.add(f'<path d="M120 240L80 {G - 60}M120 240L230 {G - 60}" stroke="{MUTE}" stroke-width="1.6" stroke-dasharray="6 6"/>')
    s.add(f'<path d="M60 {G - 40}q30-40 70-20q30-36 74-6q34-6 36 26z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    s.add(f'<rect x="300" y="{G - 230}" width="220" height="190" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    for i in range(1, 6):
        s.add(f'<path d="M{300 + i * 220 / 6:.0f} {G - 230}V{G - 40}M300 {G - 230 + i * 190 / 6:.0f}H520" stroke="{LINE_C}" stroke-width="1.2"/>')
    for (cx, cy) in ((2, 2), (3, 2), (3, 3), (4, 3)):
        s.add(f'<rect x="{300 + cx * 220 / 6:.0f}" y="{G - 230 + cy * 190 / 6:.0f}" width="{220 / 6:.0f}" height="{190 / 6:.0f}" fill="{PEACH}" stroke="{INK}" stroke-width="1"/>')
    s.text(310, G - 14, "hourly, fine grid", "lab", size=15)
    s.arrow(f"M526 {G - 140}H600", "i", 2)
    s.add(f'<rect x="610" y="{G - 160}" width="300" height="160" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>')
    rack(s, 630, w=50, h=130); rack(s, 690, w=50, h=130); rack(s, 750, w=50, h=130)
    s.add(f'<rect x="680" y="{G - 214}" width="200" height="52" rx="4" fill="{TAUPE}" stroke="{RUST}" stroke-width="3.5"/>'
          + "".join(f'<circle cx="{712 + k * 46}" cy="{G - 188}" r="16" fill="{PAPER}" stroke="{RUST}" stroke-width="2.5"/><path d="M{712 + k * 46 - 10} {G - 188}h20M{712 + k * 46} {G - 198}v20" stroke="{INK}" stroke-width="2"/>' for k in range(4)))
    s.add(f'<rect x="980" y="{G - 190}" width="24" height="150" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><circle cx="992" cy="{G - 30}" r="22" fill="{PEACH}" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="986" y="{G - 120}" width="12" height="90" fill="{PEACH}"/>')
    s.person(1100, G, 1.2, face=-1, arm=(40, -30))
    callouts(s, [(40, 230, "Satellites", ["measure the air", "every hour"], (110, 210)),
                 (300, 250, "AI forecast", ["fills a fine grid; the", "hot, humid hours show"], (410, G - 230)),
                 (600, 270, "Cooling plant", ["sized for those hours,", "not a coarse guess"], (780, G - 214)),
                 (900, 290, "The site's weather", ["the wet-bulb heat the", "plant must handle"], (992, G - 190))])
    return s.done("A satellite above a cloud measures the air; an AI forecast fills a fine grid where the hottest hours show; the data center's rooftop cooling plant is sized for those hours; a thermometer stands for the site's heat.")


def scene_for(key):
    """Return (svg, key list, title) for a topic key: 'home' or a week slug."""
    if key == "home":
        sc = pipeline("home-loop", "The loop: people set the goal, a separate checker guards every round", "H1",
                      [("Pick", "one rule, one score", "people choose both"), ("Write", "the AI drafts", "many new versions"),
                       ("Check", "a separate program", "runs fixed tests"), ("Time", "measure the ones", "that pass"), ("Keep", "a person signs off", "the old rule stays ready")], 2)
    elif key == "adrs-evolutionary-algorithm-discovery":
        sc = S.tree_search(tree={"label": "starting rule", "state": "path", "children": [
            {"label": "group A", "state": "seen", "children": [{"label": "", "value": "kept", "state": "seen"}, {"label": "", "value": "slower", "state": "seen"}]},
            {"label": "group B", "state": "path", "children": [{"label": "", "value": "best", "state": "path"}, {"label": "", "value": "kept", "state": "seen"}]},
            {"label": "group C", "state": "cut", "children": [{"label": "", "value": "kept", "state": "seen"}, {"label": "", "value": "failed", "state": "cut"}]}]},
            uid="w1-tree", title="Edited versions of one rule, grown in separate groups", no="W1",
            labels={"path": "The version with the lightest load on the busiest machine", "cut": "Thrown out: it broke a test",
                    "seen": "Run on recorded traffic and scored"})
    elif key == "feedback-loop-crisis-and-surrogate-verifiers":
        sc = sc_w2()
    elif key == "generator-verifier-separation-and-reward-hacking":
        svg = S.board("blind-test-steps", {2: "CHECKER", 3: "hides the tests", 4: "The AI never sees them", 6: "AI", 7: "writes the code",
                                           8: "Sends finished code only", 10: "CHECKER", 11: "runs tests once", 12: "In its own sealed space",
                                           14: "RESULT", 15: "keep or throw out", 16: "Cheats fail at this step"})
        svg = one_rust(svg, None).replace('fill="#e3b98f"', 'fill="#ece4d5"', 1)
        svg = re.sub(r'(<text data-l="10"[^>]*fill=")[^"]+', rf"\g<1>{S.RUST}", svg, count=1)
        return svg, [], "The checker is kept apart from the AI that writes the code"
    elif key == "tacit-knowledge-and-hybrid-classical-tools":
        sc = guarded_service()
    elif key == "enterprise-code-efficiency-and-framework-migration":
        sc = sc_w5()
    elif key == "agentic-gpu-kernels-and-microarchitecture-search":
        svg = one_rust(S.board("gpu-weights-travel"), 2)
        return svg, [], "Data travels between memory and the chip that does the arithmetic"
    elif key == "planet-scale-weather-biology-and-datacenter-codesign":
        sc = sc_w7()
    elif key == "ai-native-revision-authority-and-maturity-stages":
        sc = fallback_watchdog()
    else:
        raise KeyError(key)
    return sc.svg, sc.key, sc.title


ICONS = {"adrs-evolutionary-algorithm-discovery": "branch", "feedback-loop-crisis-and-surrogate-verifiers": "timer",
         "generator-verifier-separation-and-reward-hacking": "shield-tick", "tacit-knowledge-and-hybrid-classical-tools": "server-rack",
         "enterprise-code-efficiency-and-framework-migration": "code", "agentic-gpu-kernels-and-microarchitecture-search": "chip-outline",
         "planet-scale-weather-biology-and-datacenter-codesign": "thermometer", "ai-native-revision-authority-and-maturity-stages": "padlock-outline"}

SOURCE = {"home": "adapted: kit pipeline scene", "adrs-evolutionary-algorithm-discovery": "adapted: kit tree_search scene",
          "feedback-loop-crisis-and-surrogate-verifiers": "new: drawing of the real steps, made with kit sheet parts (Sheet, ground, person, callout)", "generator-verifier-separation-and-reward-hacking": "adapted: kit board blind-test-steps",
          "tacit-knowledge-and-hybrid-classical-tools": "new: drawn with kit sheet parts and the server-racks glyph",
          "enterprise-code-efficiency-and-framework-migration": "new: drawing of the real steps, made with kit sheet parts (Sheet, ground, person, callout)", "agentic-gpu-kernels-and-microarchitecture-search": "reused: kit board gpu-weights-travel",
          "planet-scale-weather-biology-and-datacenter-codesign": "new: drawing of the real steps, made with kit sheet parts (Sheet, ground, person, callout)",
          "ai-native-revision-authority-and-maturity-stages": "new: drawn with kit sheet parts and the server-racks glyph"}


def icon(slug, size=40):
    g = one_rust((KIT / "glyphs" / "more" / f"{ICONS[slug]}.svg").read_text().strip(), None)
    # line icons follow the text colour, so they show in both themes (some kit glyphs hard-code a dark stroke)
    g = re.sub(r'(stroke|fill)="#[0-9A-Fa-f]{6}"', r'\1="currentColor"', g)
    return g.replace("<svg ", f'<svg width="{size}" height="{size}" role="img" aria-label="" style="stroke:currentColor;color:inherit" ', 1)
