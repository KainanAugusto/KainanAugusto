"""Generate the animated SVGs used by the profile README.

Run:  python3 scripts/build_assets.py
Every visual lives in plain SVG + CSS/SMIL, so it renders on GitHub
without JavaScript, external fonts or third-party widgets.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

BG = "#0a100e"
PANEL = "#0e1714"
MINT = "#74e4c1"
TEXT = "#eef5f2"
SOFT = "#cfe0da"
MUTED = "#8ea39b"
WARM = "#f5c26b"

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
MONO_CHAR = 0.61  # average advance of the mono stack, in em

BASE_STYLE = f"""
  .sans{{font-family:{SANS}}}
  .mono{{font-family:{MONO}}}
  .pulse{{animation:pulse 2.4s ease-in-out infinite}}
  @keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
  .blink{{animation:blink 1.1s steps(1) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
"""


def frame(w, h, body, style="", title="", desc=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">
<title id="t">{escape(title)}</title>
<desc id="d">{escape(desc)}</desc>
<style>{BASE_STYLE}{style}</style>
{body}
</svg>
"""


def card_bg(w, h, rx=24, glow_x="80%", glow_y="40%", grid=True):
    pattern = f"""<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{MINT}" stroke-opacity=".055"/></pattern>""" if grid else ""
    return f"""<defs>
  {pattern}
  <radialGradient id="glow" cx="{glow_x}" cy="{glow_y}" r="55%">
    <stop offset="0" stop-color="{MINT}" stop-opacity=".18"/>
    <stop offset="1" stop-color="{MINT}" stop-opacity="0"/>
  </radialGradient>
</defs>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="{BG}" stroke="{MINT}" stroke-opacity=".22"/>
{f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="url(#grid)"/>' if grid else ''}
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="url(#glow)"/>"""


def chip(x, y, label, size=15, h=34, active_delay=None):
    w = round(len(label) * size * MONO_CHAR + 28)
    anim = ""
    if active_delay is not None:
        anim = f' style="animation:chipglow 6s ease-in-out {active_delay:.2f}s infinite"'
    return w, f"""<g>
  <rect class="chip" x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{PANEL}" stroke="{MINT}" stroke-opacity=".28"{anim}/>
  <text class="mono" x="{x + w/2}" y="{y + h/2 + size*0.36:.1f}" font-size="{size}" fill="{SOFT}" text-anchor="middle">{escape(label)}</text>
</g>"""


# --------------------------------------------------------------------------- header
def header():
    W, H = 1280, 400
    cx, cy = 1010, 200
    subtitles = [
        "Java · Quarkus · Spring Boot backends",
        "TypeScript · React · Next.js interfaces",
        "LLM pipelines with typed outputs",
        "From data model to production",
    ]
    sub_svg = "\n".join(
        f'<text class="mono rot" style="animation-delay:{i*3}s" x="64" y="268" font-size="19" fill="{MINT}">→ {escape(s)}</text>'
        for i, s in enumerate(subtitles)
    )

    def orbit_node(label, r, dur, offset):
        w = round(len(label) * 13 * MONO_CHAR + 22)
        path = f"M{r},0 A{r},{r} 0 1,1 -{r},0 A{r},{r} 0 1,1 {r},0"
        return f"""<g>
    <animateMotion dur="{dur}s" begin="-{offset}s" repeatCount="indefinite" path="{path}"/>
    <rect x="{-w/2}" y="-14" width="{w}" height="28" rx="14" fill="{PANEL}" stroke="{MINT}" stroke-opacity=".55"/>
    <text class="mono" x="0" y="4.6" font-size="13" fill="{TEXT}" text-anchor="middle">{escape(label)}</text>
  </g>"""

    # Both rings share one period, so nodes keep fixed relative angles and never collide:
    # inner ring at 0/90/180/270 degrees, outer ring offset by 45 degrees.
    period = 36
    at = lambda deg: period * deg / 360
    ring2 = [("Java", at(0)), ("TypeScript", at(90)), ("React", at(180)), ("Node.js", at(270))]
    ring3 = [("Quarkus", at(45)), ("PostgreSQL", at(135)), ("LLM APIs", at(225)), ("Spring Boot", at(315))]
    nodes = "\n".join(orbit_node(l, 112, period, o) for l, o in ring2)
    nodes += "\n" + "\n".join(orbit_node(l, 162, period, o) for l, o in ring3)

    blips = [(62, -40, 0), (-90, 70, 1.3), (128, 64, 2.1), (-40, -128, 2.9), (30, 96, 3.5)]
    blip_svg = "\n".join(
        f'<circle class="blip" cx="{bx}" cy="{by}" r="4" fill="{MINT}" style="animation-delay:{d}s"/>'
        for bx, by, d in blips
    )

    style = f"""
  .rot{{opacity:0;animation:cycle 12s infinite}}
  @keyframes cycle{{0%{{opacity:0;transform:translateY(10px)}}4%{{opacity:1;transform:none}}22%{{opacity:1;transform:none}}26%{{opacity:0;transform:translateY(-10px)}}100%{{opacity:0}}}}
  .blip{{opacity:0;animation:blip 4s ease-out infinite;transform-box:fill-box;transform-origin:center}}
  @keyframes blip{{0%{{opacity:0;transform:scale(.3)}}8%{{opacity:1;transform:scale(1.25)}}20%{{transform:scale(1)}}70%{{opacity:.15}}100%{{opacity:0}}}}
  .ring{{fill:none;stroke:{MINT}}}
  .core{{animation:core 3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
  @keyframes core{{0%,100%{{transform:scale(1);opacity:.85}}50%{{transform:scale(1.12);opacity:1}}}}
"""
    body = f"""{card_bg(W, H, glow_x="79%", glow_y="50%")}
<defs>
  <linearGradient id="sweep" x1="0" y1="1" x2="1" y2="0">
    <stop offset="0" stop-color="{MINT}" stop-opacity="0"/>
    <stop offset="1" stop-color="{MINT}" stop-opacity=".38"/>
  </linearGradient>
</defs>

<!-- left: identity -->
<text class="mono" x="64" y="88" font-size="16" fill="{MUTED}">~/kainan <tspan fill="{MINT}">$</tspan> whoami</text>
<rect class="blink" x="248" y="74" width="9" height="18" fill="{MINT}"/>
<text class="sans" x="60" y="172" font-size="68" font-weight="750" fill="{TEXT}" letter-spacing="-1.5">Kainan Bradachi<tspan fill="{MINT}">.</tspan></text>
<text class="sans" x="64" y="218" font-size="27" font-weight="600" fill="{SOFT}">Full Stack Engineer</text>
{sub_svg}

<g transform="translate(64,312)">
  <rect width="318" height="38" rx="19" fill="{PANEL}" stroke="{MINT}" stroke-opacity=".3"/>
  <circle class="pulse" cx="22" cy="19" r="6" fill="{MINT}"/>
  <text class="mono" x="38" y="24.5" font-size="14.5" fill="{SOFT}">Open to remote &amp; relocation</text>
  <rect x="332" width="176" height="38" rx="19" fill="{PANEL}" stroke="{MINT}" stroke-opacity=".3"/>
  <text class="mono" x="420" y="24.5" font-size="14.5" fill="{SOFT}" text-anchor="middle">Brazil · UTC−3</text>
</g>

<!-- right: stack radar -->
<g transform="translate({cx},{cy})">
  <circle class="ring" r="62" stroke-opacity=".22"/>
  <circle class="ring" r="112" stroke-opacity=".16" stroke-dasharray="3 7"/>
  <circle class="ring" r="162" stroke-opacity=".12"/>
  <path d="M-172 0H172M0 -172V172" stroke="{MINT}" stroke-opacity=".07"/>
  <path d="M0 0 L162 0 A162 162 0 0 0 124.1 -104.1 Z" fill="url(#sweep)">
    <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/>
  </path>
  {blip_svg}
  <circle class="core" r="27" fill="{PANEL}" stroke="{MINT}" stroke-width="1.5"/>
  <text class="mono" y="5.5" font-size="15" font-weight="700" fill="{MINT}" text-anchor="middle">KB</text>
  {nodes}
</g>"""
    return frame(W, H, body, style,
                 "Kainan Bradachi — Full Stack Engineer",
                 "Animated header: Full Stack Engineer working with Java, Quarkus, TypeScript, React, Node.js, PostgreSQL and LLM APIs. Based in Brazil (UTC−3), open to remote roles and relocation.")


# --------------------------------------------------------------------------- stack
def stack():
    W = 1280
    rows = [
        ("Backend", ["Java", "Quarkus", "Spring Boot", "Node.js", "NestJS", "Python", "FastAPI", "RabbitMQ"]),
        ("Frontend", ["TypeScript", "React", "Next.js", "Vue.js", "Tailwind CSS", "React Native"]),
        ("Data & Ops", ["PostgreSQL", "MongoDB", "Redis", "Docker", "AWS", "GitHub Actions", "GitLab CI"]),
        ("AI", ["OpenAI API", "Gemini API", "Multi-agent pipelines", "Structured outputs", "Claude Code"]),
        ("Testing", ["JUnit 5", "Mockito", "Testcontainers", "Playwright"]),
    ]
    row_h = 62
    H = 48 + row_h * len(rows)
    parts = []
    delay = 0.0
    for i, (label, items) in enumerate(rows):
        y = 34 + i * row_h
        parts.append(f'<text class="mono" x="48" y="{y + 22}" font-size="14" fill="{MUTED}" letter-spacing="2">{escape(label.upper())}</text>')
        x = 236
        for it in items:
            w, svg = chip(x, y, it, active_delay=delay)
            parts.append(svg)
            x += w + 12
            delay += 0.18
    style = f"""
  @keyframes chipglow{{0%,12%,100%{{stroke-opacity:.28;fill:{PANEL}}}4%{{stroke-opacity:1;fill:#12312a}}}}
"""
    body = f"""{card_bg(W, H, glow_x="10%", glow_y="0%", grid=False)}
<defs><linearGradient id="scan" x1="0" x2="1">
  <stop offset="0" stop-color="{MINT}" stop-opacity="0"/><stop offset=".5" stop-color="{MINT}" stop-opacity=".09"/><stop offset="1" stop-color="{MINT}" stop-opacity="0"/>
</linearGradient></defs>
<rect y="1" width="220" height="{H-2}" fill="url(#scan)">
  <animate attributeName="x" from="-220" to="{W}" dur="7s" repeatCount="indefinite"/>
</rect>
{''.join(parts)}"""
    alt = "; ".join(f"{l}: {', '.join(i)}" for l, i in rows)
    return frame(W, H, body, style, "Tech stack", alt)


# --------------------------------------------------------------------------- project cards
def motif_orbit():
    return f"""<g transform="translate(512,78)">
  <circle r="20" fill="{PANEL}" stroke="{MINT}" stroke-width="1.5"/>
  <ellipse rx="62" ry="24" fill="none" stroke="{MINT}" stroke-opacity=".35" stroke-dasharray="4 6" transform="rotate(-18)"/>
  <g transform="rotate(-18)"><circle r="5.5" fill="{WARM}">
    <animateMotion dur="4.5s" repeatCount="indefinite" path="M62,0 A62,24 0 1,1 -62,0 A62,24 0 1,1 62,0"/></circle></g>
  <path d="M-80 46 Q-20 10 40 -48" fill="none" stroke="{MINT}" stroke-width="2" stroke-dasharray="6 8" stroke-opacity=".7">
    <animate attributeName="stroke-dashoffset" from="0" to="-56" dur="1.6s" repeatCount="indefinite"/></path>
</g>"""


def motif_bars():
    bars = []
    heights = [(30, 62), (52, 28), (70, 44), (40, 76), (60, 36)]
    for i, (a, b) in enumerate(heights):
        x = 452 + i * 24
        bars.append(f"""<rect x="{x}" width="15" rx="3" fill="{MINT if i != 3 else WARM}" fill-opacity="{.85 if i == 3 else .55}">
    <animate attributeName="height" values="{a};{b};{a}" dur="3.2s" begin="{i*0.25}s" repeatCount="indefinite"/>
    <animate attributeName="y" values="{120-a};{120-b};{120-a}" dur="3.2s" begin="{i*0.25}s" repeatCount="indefinite"/></rect>""")
    return f"""<g>{''.join(bars)}
  <path d="M446 120H572" stroke="{MINT}" stroke-opacity=".35"/>
  <text class="mono" x="572" y="40" font-size="13" fill="{WARM}" text-anchor="end">94% match</text></g>"""


def motif_pipeline():
    xs = [430, 465, 500, 535, 570]
    nodes = "".join(
        f'<circle cx="{x}" cy="78" r="9" fill="{PANEL}" stroke="{MINT}" stroke-width="1.5"><animate attributeName="fill" values="{PANEL};#1d5244;{PANEL}" dur="2.5s" begin="{i*0.5}s" repeatCount="indefinite"/></circle>'
        for i, x in enumerate(xs))
    return f"""<g>
  <path d="M430 78H570" stroke="{MINT}" stroke-opacity=".4" stroke-width="2"/>
  <path d="M465 78 Q482 46 500 78" fill="none" stroke="{MINT}" stroke-opacity=".3" stroke-dasharray="3 4"/>
  {nodes}
  <circle r="4.5" fill="{WARM}"><animateMotion dur="2.5s" repeatCount="indefinite" path="M430 78H570"/></circle>
  <text class="mono" x="570" y="118" font-size="13" fill="{MUTED}" text-anchor="end">5 agents · typed I/O</text></g>"""


def motif_checklist():
    rows = []
    for i in range(3):
        y = 44 + i * 30
        rows.append(f"""<rect x="440" y="{y}" width="18" height="18" rx="4" fill="none" stroke="{MINT}" stroke-opacity=".6"/>
  <path d="M444 {y+9} l4 4 l7 -9" fill="none" stroke="{MINT}" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="20" stroke-dashoffset="20">
    <animate attributeName="stroke-dashoffset" values="20;20;0;0;20" keyTimes="0;{0.1+i*0.18:.2f};{0.2+i*0.18:.2f};.9;1" dur="4s" repeatCount="indefinite"/></path>
  <rect x="468" y="{y+6}" width="{70 - i*12}" height="6" rx="3" fill="{SOFT}" fill-opacity=".25"/>""")
    return f"""<g>{''.join(rows)}
  <g transform="translate(560,72)">
    <path d="M-14 -4 A15 15 0 0 1 12 -8 M14 4 A15 15 0 0 1 -12 8" fill="none" stroke="{WARM}" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M12 -8 l1 -7 M12 -8 l-7 -1 M-12 8 l-1 7 M-12 8 l7 1" stroke="{WARM}" stroke-width="2.2" stroke-linecap="round"/>
    <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="5s" repeatCount="indefinite" additive="sum"/>
  </g></g>"""


PROJECTS = [
    ("spacek", "DATA · FULL STACK", "SpaceK",
     ["Space-launch analytics on the full Launch", "Library 2 archive, from 1957 to next week."],
     ["Resumable, idempotent backfill under a 15 req/h", "limit, tracked by an auditable request ledger."],
     ["Next.js", "NestJS", "PostgreSQL", "D3"], motif_orbit),
    ("filmetriks", "ANALYTICS · RECOMMENDATIONS", "Filmetriks",
     ["Movie discovery where every score shows", "its full calculation, open on screen."],
     ["Bayesian-corrected quality and explainable", "similarity: a 94% match comes with the why."],
     ["Next.js", "NestJS", "TypeScript", "Zod"], motif_bars),
    ("bs-detector", "AI · LLM PIPELINE", "BS Detector",
     ["Multi-agent LLM pipeline that flags miscited", "authority and contradictions in a legal brief."],
     ["5 agents with typed Pydantic contracts, quote-", "grounded flags and a deterministic fallback."],
     ["Python", "FastAPI", "OpenAI", "Pydantic"], motif_pipeline),
    ("opschecklist", "PRODUCT · OFFLINE-FIRST", "OpsChecklist",
     ["Digital operational checklists for shifts", "that still run on paper today."],
     ["Offline-first PWA: IndexedDB queue with", "idempotent sync, no duplicates on retry."],
     ["Next.js", "NestJS", "PostgreSQL", "IndexedDB"], motif_checklist),
    ("fominha", "PRODUCT · LIVE IN PRODUCTION", "Fominha",
     ["Installable web app for amateur sports groups:", "RSVP with waitlist, balanced teams, fee split."],
     ["Real-time via Postgres LISTEN/NOTIFY, push,", "passkeys; Vitest and Playwright suites."],
     ["Next.js", "PostgreSQL", "Drizzle", "Playwright"], lambda: motif_ball()),
    ("cobrazap", "JAVA · FINTECH", "CobraZap",
     ["Recurring billing for small businesses:", "Pix QR codes and WhatsApp reminders."],
     ["Quarkus on Java 21: idempotent charge", "engine, rotating JWT, idempotent webhooks."],
     ["Java 21", "Quarkus", "PostgreSQL", "Redis"], lambda: motif_chat()),
    ("price-flyers", "AI · MULTIMODAL LLM", "Price Flyers",
     ["Extracts offers from supermarket flyers", "with a single multimodal Gemini call."],
     ["Zod-validated output plus human review:", "the AI never publishes a price on its own."],
     ["Gemini", "NestJS", "Next.js", "Zod"], lambda: motif_scan()),
]


def motif_ball():
    return f"""<g>
  <path d="M440 120H580" stroke="{MINT}" stroke-opacity=".35"/>
  <path d="M510 120V64" stroke="{SOFT}" stroke-opacity=".6" stroke-width="2"/>
  <rect x="498" y="62" width="24" height="22" fill="none" stroke="{SOFT}" stroke-opacity=".35" stroke-dasharray="3 3"/>
  <path d="M448 116 Q510 0 572 116" fill="none" stroke="{MINT}" stroke-opacity=".25" stroke-dasharray="4 6"/>
  <circle r="8" fill="{WARM}">
    <animateMotion dur="2.4s" repeatCount="indefinite" path="M448 112 Q510 -4 572 112 Q510 -4 448 112" keyTimes="0;0.5;1" keyPoints="0;0.5;1" calcMode="linear"/>
  </circle>
  <text class="mono" x="580" y="40" font-size="13" fill="{MINT}" text-anchor="end">12/12 ✓</text></g>"""


def motif_chat():
    return f"""<g>
  <g style="animation:pop 4s ease-in-out infinite">
    <rect x="430" y="30" width="118" height="30" rx="12" fill="{PANEL}" stroke="{MINT}" stroke-opacity=".5"/>
    <text class="mono" x="489" y="50" font-size="12.5" fill="{SOFT}" text-anchor="middle">R$ 120 · due</text>
  </g>
  <g style="animation:pop 4s ease-in-out 1.2s infinite">
    <rect x="462" y="72" width="118" height="30" rx="12" fill="#12312a" stroke="{MINT}"/>
    <text class="mono" x="521" y="92" font-size="12.5" fill="{MINT}" text-anchor="middle">Pix paid ✓</text>
  </g>
  <g transform="translate(560,126)"><rect x="-9" y="-9" width="18" height="18" transform="rotate(45)" fill="none" stroke="{WARM}" stroke-width="2">
    <animateTransform attributeName="transform" type="rotate" values="45;135;45" dur="4s" repeatCount="indefinite"/></rect></g>
  <style>@keyframes pop{{0%,100%{{opacity:.25}}15%,70%{{opacity:1}}}}</style></g>"""


def motif_scan():
    return f"""<g>
  <rect x="462" y="22" width="84" height="104" rx="6" fill="{PANEL}" stroke="{MINT}" stroke-opacity=".5"/>
  <rect x="472" y="34" width="30" height="22" rx="3" fill="{SOFT}" fill-opacity=".18"/>
  <rect x="508" y="34" width="28" height="22" rx="3" fill="{SOFT}" fill-opacity=".18"/>
  <rect x="472" y="64" width="64" height="8" rx="3" fill="{SOFT}" fill-opacity=".18"/>
  <rect x="472" y="80" width="44" height="8" rx="3" fill="{SOFT}" fill-opacity=".18"/>
  <rect x="472" y="96" width="56" height="8" rx="3" fill="{SOFT}" fill-opacity=".18"/>
  <rect x="460" y="22" width="88" height="3" fill="{MINT}" fill-opacity=".85">
    <animate attributeName="y" values="22;123;22" dur="3s" repeatCount="indefinite"/></rect>
  <text class="mono" x="580" y="48" font-size="12" fill="{WARM}" text-anchor="end" style="animation:pop 3s ease-in-out infinite">{{ }}</text>
  <text class="mono" x="580" y="118" font-size="12" fill="{MINT}" text-anchor="end">8/8</text>
  <style>@keyframes pop{{0%,100%{{opacity:.2}}50%{{opacity:1}}}}</style></g>"""


def project_card(slug, label, title, lines, proof, chips, motif):
    W, H = 600, 340
    body_lines = "\n".join(
        f'<text class="sans" x="36" y="{150 + i*28}" font-size="19" fill="{SOFT}">{escape(l)}</text>' for i, l in enumerate(lines))
    proof_lines = "\n".join(
        f'<text class="sans" x="52" y="{222 + i*26}" font-size="17.5" fill="{MINT}">{escape(l)}</text>' for i, l in enumerate(proof))
    chip_svg, x = [], 36
    for c in chips:
        w, svg = chip(x, 278, c, size=13.5, h=30)
        chip_svg.append(svg)
        x += w + 9
    style = f"""
  .card-hover{{animation:breathe 6s ease-in-out infinite}}
  @keyframes breathe{{0%,100%{{stroke-opacity:.22}}50%{{stroke-opacity:.5}}}}
"""
    body = f"""{card_bg(W, H, rx=20, glow_x="92%", glow_y="10%", grid=False)}
<rect class="card-hover" x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{MINT}"/>
<text class="mono" x="36" y="48" font-size="13" fill="{MUTED}" letter-spacing="2">{escape(label)}</text>
<text class="sans" x="34" y="96" font-size="36" font-weight="750" fill="{TEXT}" letter-spacing="-.5">{escape(title)}</text>
{motif()}
{body_lines}
<rect x="36" y="204" width="3" height="52" rx="1.5" fill="{MINT}" fill-opacity=".7"/>
{proof_lines}
{''.join(chip_svg)}"""
    return frame(W, H, body, style, f"{title} — {label.title()}", " ".join(lines + proof) + " Stack: " + ", ".join(chips) + ".")


# --------------------------------------------------------------------------- footer
def footer():
    W, H = 1280, 96
    body = f"""{card_bg(W, H, rx=18, glow_x="50%", glow_y="50%", grid=False)}
<path d="M48 48H1232" stroke="{MINT}" stroke-opacity=".15"/>
<circle r="5" fill="{MINT}"><animateMotion dur="5s" repeatCount="indefinite" path="M48 48H1232"/></circle>
<rect x="455" y="28" width="370" height="40" rx="20" fill="{BG}" stroke="{MINT}" stroke-opacity=".3"/>
<text class="mono" x="640" y="53.5" font-size="16" fill="{SOFT}" text-anchor="middle">kainan.site <tspan fill="{MINT}">·</tspan> let's build something</text>"""
    return frame(W, H, body, "", "kainan.site", "Footer: kainan.site, let's build something.")


def main():
    (ASSETS / "projects").mkdir(parents=True, exist_ok=True)
    (ASSETS / "header.svg").write_text(header(), encoding="utf-8")
    (ASSETS / "stack.svg").write_text(stack(), encoding="utf-8")
    (ASSETS / "footer.svg").write_text(footer(), encoding="utf-8")
    for p in PROJECTS:
        (ASSETS / "projects" / f"{p[0]}.svg").write_text(project_card(*p), encoding="utf-8")
    print("assets written to", ASSETS)


if __name__ == "__main__":
    main()
