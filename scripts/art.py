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
        sc = pipeline("w2-pipe", "A fast first check in front of a slow exact one", "W2",
                      [("Draft", "the AI writes", "many chip designs"), ("Screen", "a fast model guesses", "each design's result"),
                       ("Exact", "the slow simulator", "checks the few left"), ("Compare", "the guess against", "the exact result"), ("Sign", "a person signs off", "only on exact results")], 2)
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
        sc = pipeline("w5-pipe", "From the costliest code to a change a person reviews", "W5",
                      [("Profile", "find the code", "that costs most to run"), ("Edit", "the AI proposes", "a smaller change"),
                       ("Build", "machines compile", "and run the tests"), ("Guide", "written steps for", "moving to new tools"), ("Review", "a person reads", "only checked changes")], 2)
    elif key == "agentic-gpu-kernels-and-microarchitecture-search":
        svg = one_rust(S.board("gpu-weights-travel"), 2)
        return svg, [], "Data travels between memory and the chip that does the arithmetic"
    elif key == "planet-scale-weather-biology-and-datacenter-codesign":
        sc = pipeline("w7-pipe", "From fresh weather data to the size of a cooling plant", "W7",
                      [("Observe", "satellites measure", "the air"), ("Forecast", "an AI weather model", "fills a fine grid"),
                       ("Site", "the hottest, most", "humid hours"), ("Size", "choose the cooling", "for those hours"), ("Decide", "a person approves", "the building plan")], 3)
    elif key == "ai-native-revision-authority-and-maturity-stages":
        sc = fallback_watchdog()
    else:
        raise KeyError(key)
    return sc.svg, sc.key, sc.title


ICONS = {"adrs-evolutionary-algorithm-discovery": "branch", "feedback-loop-crisis-and-surrogate-verifiers": "stopwatch",
         "generator-verifier-separation-and-reward-hacking": "shield-tick", "tacit-knowledge-and-hybrid-classical-tools": "server-rack",
         "enterprise-code-efficiency-and-framework-migration": "code", "agentic-gpu-kernels-and-microarchitecture-search": "chip-outline",
         "planet-scale-weather-biology-and-datacenter-codesign": "thermometer", "ai-native-revision-authority-and-maturity-stages": "padlock-outline"}

SOURCE = {"home": "adapted: kit pipeline scene", "adrs-evolutionary-algorithm-discovery": "adapted: kit tree_search scene",
          "feedback-loop-crisis-and-surrogate-verifiers": "adapted: kit pipeline scene", "generator-verifier-separation-and-reward-hacking": "adapted: kit board blind-test-steps",
          "tacit-knowledge-and-hybrid-classical-tools": "new: drawn with kit sheet parts and the server-racks glyph",
          "enterprise-code-efficiency-and-framework-migration": "adapted: kit pipeline scene", "agentic-gpu-kernels-and-microarchitecture-search": "reused: kit board gpu-weights-travel",
          "planet-scale-weather-biology-and-datacenter-codesign": "adapted: kit pipeline scene",
          "ai-native-revision-authority-and-maturity-stages": "new: drawn with kit sheet parts and the server-racks glyph"}


def icon(slug, size=40):
    g = one_rust((KIT / "glyphs" / "more" / f"{ICONS[slug]}.svg").read_text().strip(), None).replace(S.TAN, S.INK)
    return g.replace("<svg ", f'<svg width="{size}" height="{size}" role="img" aria-label="" ', 1)
