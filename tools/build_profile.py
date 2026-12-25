"""Builds the Matily Labs organisation profile: SVG artwork in profile/assets and profile/README.md.

Run from the repository root:  python tools/build_profile.py
GitHub does not run CSS or scripts in a README, so every styled piece is an SVG image.
Each image has a light and a dark file; the README picks one with <picture>.
Star and download counts are live shields.io badges, so no number here goes stale.
"""
import base64, html, pathlib, textwrap
esc = html.escape
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "profile" / "assets"
RAW = "https://raw.githubusercontent.com/MatilyLabs/.github/main/profile/assets/"
LOGO = base64.b64encode((ROOT / "tools" / "logo.png").read_bytes()).decode()
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

IC = {
 "db": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v6c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12v6c0 1.7 3.1 3 7 3s7-1.3 7-3v-6"/>',
 "up": '<path d="M4 14v6h6M20 10V4h-6M4 20l7-7M20 4l-7 7"/>',
 "check": '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="m8 12 3 3 5-6"/>',
 "md": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M6.5 15V9l2.5 3 2.5-3v6M15 12.5l2 2.5 2-2.5M17 9v6"/>',
 "sigma": '<path d="M17 5H7l5 7-5 7h10"/>',
 "trash": '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
 "box": '<rect x="3" y="4" width="18" height="5" rx="1"/><path d="M5 9v10a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9M10 13h4"/>',
 "cloud": '<path d="M7 18a4 4 0 0 1-.5-8A6 6 0 0 1 18 9.5a4 4 0 0 1-1 8.5"/><path d="M12 12v8M9 15l3-3 3 3"/>',
 "bars": '<path d="M5 20V10M12 20V4M19 20v-7"/>',
 "down": '<path d="M12 4v11M7 11l5 5 5-5M5 20h14"/>',
 "person": '<circle cx="12" cy="7" r="3.5"/><path d="M5 21c0-4 3-7 7-7s7 3 7 7"/>',
 "bridge": '<rect x="3" y="7" width="7" height="10" rx="1.5"/><rect x="14" y="7" width="7" height="10" rx="1.5"/><path d="M10 12h4"/>',
 "layers": '<path d="m12 3 9 5-9 5-9-5 9-5zM3 12l9 5 9-5M3 16l9 5 9-5"/>',
 "pin": '<path d="M12 21s7-6.5 7-11.5a7 7 0 0 0-14 0C5 14.5 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
}
# id, name, shelf, note, tagline, url, repo, icon, status
T = [
 ("nextgenup", "NextGenUp", "Apps", "Android · Windows · Mac · Linux", "Free AI tools for video, photos & audio — on Android, Mac, Windows & Linux.", "https://matily.org/nextgenup/", "riponcm/nextgenUp", "up", "Live"),
 ("gemtype", "GemType", "Apps", "Keyboard · extension · desktop", "The free, open-source Grammarly alternative — browser, desktop, Word, Android & iPhone.", "https://gemtype.matily.org", "riponcm/GemType", "check", "Live"),
 ("markdownly", "MarkDownly", "Apps", "Windows · macOS · Linux", "The free Markdown editor and viewer — double-click the preview to jump to the source.", "https://matily.org/MarkDownly/", "MatilyLabs/MarkDownly", "md", "Live"),
 ("texowl", "TexOwl", "Apps", "Windows · macOS · Linux", "The free, offline LaTeX editor and Overleaf alternative — compiles on your own computer.", "https://matily.org/TexOwl/", "MatilyLabs/TexOwl", "sigma", "Live"),
 ("jharu", "Jharu", "Apps", "macOS · Windows", "A free, open-source disk cleaner for developers — macOS & Windows.", "https://jharu.matily.org", "riponcm/Jharu", "trash", "Live"),
 ("maxrar", "MaxRAR", "Apps", "Desktop app", "Know what you unpack — a free archive manager that opens RAR.", "https://matily.org/maxrar/", "MatilyLabs/MaxRAR", "box", "Beta"),
 ("meghxl", "MeghXL", "Apps", "Self-hosted", "Your team's private transfer cloud — send any file across your LAN.", "https://matily.org/meghxl/", "riponcm/MeghXL", "cloud", "Live"),
 ("litrank", "LitRank", "Add-ons", "Browser extension", "Literature review for Google Scholar — journal ranks, a search log and author analysis.", "https://matily.org/litrank/", "riponcm/LitRank", "bars", "Live"),
 ("media-grabber", "Media Grabber", "Add-ons", "Chrome extension", "Free, open-source video downloader for Chrome — one MP4, any stream, any audio as MP3.", "https://chromewebstore.google.com/detail/ddabljeecabankgggocbidpkhgiggjeo", "riponcm/media-grabber", "down", "Live"),
 ("charai", "CharAI", "Add-ons", "Agent skill", "Draw any person as data, direct them with a script — 2D character animation for AI agents.", "https://matily.org/CharAI/", "riponcm/CharAI", "person", "Live"),
 ("webmbridge", "webmbridge", "Add-ons", "Premiere Pro panel", "One-click WebM importer for Adobe Premiere Pro.", "https://github.com/riponcm/webmbridge", "riponcm/webmbridge", "bridge", "Live"),
 ("projectmem", "projectmem", "Python packages", "pip install projectmem", "A local-first memory layer that makes AI coding agents experienced — not amnesiac.", "https://projectmem.dev", "riponcm/projectmem", "db", "Live"),
 ("geoeq", "GeoEQ", "Python packages", "pip install geoeq", "A comprehensive Python library for geotechnical engineering.", "https://geoeq.org", "geoeq/geoeq", "layers", "Beta"),
 ("acadgis", "AcadGIS", "Python packages", "pip install acadgis", "Publication-ready study-area maps for research — in a few lines of Python.", "https://acadgis.com", "riponcm/AcadGIS", "pin", "Live"),
]
BY = {t[0]: t for t in T}
FEATURED = ["projectmem", "nextgenup", "gemtype"]
SHELVES = ["Apps", "Add-ons", "Python packages"]

PAL = {
 "light": dict(card="#ffffff", line="#d5dad7", ink="#0c110f", ink2="#3a423e", ink3="#5a645f", tile="#14604a", tico="#ffffff"),
 "dark":  dict(card="#161b22", line="#30363d", ink="#f0f6fc", ink2="#c9d1d9", ink3="#8b949e", tile="#1a7a5d", tico="#ffffff"),
}
def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f'<title>{esc(label)}</title>{body}</svg>')
def icon(k, x, y, s, stroke, sw=1.8):
    return f'<g transform="translate({x},{y}) scale({s/24})" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</g>'
def chip(xr, y, status, style):
    w = 26 + 7.2 * len(status)
    if style == "char":
        bg, fg, bd = "none", "#ffd166" if status == "Live" else "#ffb37a", ' stroke="%s"' % ("#6b5a2a" if status == "Live" else "#6b452a")
    else:
        bg, fg, bd = ("#ffe27a", "#241b00", "") if status == "Live" else ("#ffc58a", "#2b1700", "")
    return (f'<rect x="{xr-w:.0f}" y="{y}" width="{w:.0f}" height="22" rx="11" fill="{bg}"{bd}/>'
            f'<circle cx="{xr-w+11:.0f}" cy="{y+11}" r="3" fill="{fg}"/>'
            f'<text x="{xr-w+19:.0f}" y="{y+15.5}" font-family="{FONT}" font-size="12" font-weight="600" fill="{fg}">{status}</text>')
def lines(text, x, y, n, size, fill, lh, maxl):
    ls = textwrap.wrap(text, n)[:maxl]
    return "".join(f'<text x="{x}" y="{y+i*lh}" font-family="{FONT}" font-size="{size}" fill="{fill}">{esc(l)}</text>' for i, l in enumerate(ls))

def card(t, pal, style):
    _id, name, shelf, note, tag, url, repo, ik, status = t
    p = PAL[pal]; W, H = 440, 138
    mono = shelf == "Python packages"
    if style == "plain":      # concept C: no box, a hairline underneath, outlined icon
        frame = f'<line x1="0" y1="{H-.5}" x2="{W}" y2="{H-.5}" stroke="{p["line"]}"/>'
        tile = f'<circle cx="42" cy="42" r="21.5" fill="none" stroke="{p["tile"]}" stroke-width="1.5"/>' + icon(ik, 30, 30, 24, p["tile"])
    else:
        frame = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{p["card"]}" stroke="{p["line"]}"/>'
        tile = f'<rect x="20" y="20" width="44" height="44" rx="11" fill="{p["tile"]}"/>' + icon(ik, 30, 30, 24, p["tico"])
    body = (frame + tile
        + f'<text x="78" y="39" font-family="{FONT}" font-size="17.5" font-weight="700" fill="{p["ink"]}">{esc(name)}</text>'
        + f'<text x="78" y="58" font-family="{MONO if mono else FONT}" font-size="12.5" fill="{p["ink3"]}">{esc(note)}</text>'
        + chip(W-20, 22, status, "char" if pal == "char" else "std")
        + lines(tag, 20, 92, 58, 13.5, p["ink2"], 20, 2))
    return svg(W, H, body, f"{name}: {tag}")

def feat(t, pal, style):
    _id, name, shelf, note, tag, url, repo, ik, status = t
    p = PAL[pal]; W, H = 290, 214
    if style == "plain":
        frame = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="none" stroke="{p["line"]}"/>'
        tile = f'<circle cx="46" cy="46" r="23.5" fill="none" stroke="{p["tile"]}" stroke-width="1.5"/>' + icon(ik, 33, 33, 26, p["tile"])
    else:
        frame = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{p["card"]}" stroke="{p["line"]}"/>'
        tile = f'<rect x="22" y="22" width="48" height="48" rx="12" fill="{p["tile"]}"/>' + icon(ik, 33, 33, 26, p["tico"])
    body = (frame + tile + chip(W-22, 24, status, "char" if pal == "char" else "std")
        + f'<text x="22" y="104" font-family="{FONT}" font-size="20" font-weight="700" fill="{p["ink"]}">{esc(name)}</text>'
        + f'<text x="22" y="124" font-family="{MONO if shelf == "Python packages" else FONT}" font-size="12.5" fill="{p["ink3"]}">{esc(note)}</text>'
        + lines(tag, 22, 152, 38, 13.5, p["ink2"], 20, 3))
    return svg(W, H, body, f"{name}: {tag}")

RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
def logo(x, y, s):
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*.27:.0f}" fill="#fff"/>'
            f'<image href="data:image/png;base64,{LOGO}" x="{x+s*.18:.1f}" y="{y+s*.18:.1f}" width="{s*.64:.1f}" height="{s*.64:.1f}"/>')
def pills(items, x, y, stroke, fill):
    out = ""
    for it in items:
        w = 26 + 8.1 * len(it)
        out += f'<rect x="{x}" y="{y}" width="{w:.0f}" height="32" rx="16" fill="none" stroke="{stroke}"/><text x="{x+w/2:.0f}" y="{y+21}" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="600" fill="{fill}">{it}</text>'
        x += w + 10
    return out


ROTATE = ["projectmem", "nextgenup", "gemtype", "texowl", "markdownly", "charai", "meghxl", "maxrar"]
def hero(pal):
    """'We build <tool>': the tool name, its tagline and its icon change together, one tool every 2.6 seconds."""
    W, H = 1280, 420
    L = pal == "light"
    bg, bd, ink, ink2, ink3 = ("#ffffff", "#d5dad7", "#0c110f", "#3a423e", "#5a645f") if L else ("#0d1117", "#30363d", "#f0f6fc", "#c9d1d9", "#8b949e")
    name_c, tile_on, tile_off, ico_off = ("#14604a", "#14604a", "#f6f7f7", "#14604a") if L else ("#ffd166", "#1a7a5d", "#161b22", "#8b949e")
    names = [BY[i] for i in ROTATE]
    per = 2.6; D = per * len(names); step = 100 / len(names)
    css = (f"@keyframes rot{{0%{{opacity:0;transform:translateY(18px)}}{step*.14:.2f}%{{opacity:1;transform:none}}{step*.86:.2f}%{{opacity:1;transform:none}}{step:.2f}%,100%{{opacity:0;transform:translateY(-18px)}}}}"
           f"@keyframes lit{{0%{{opacity:0}}{step*.14:.2f}%,{step*.86:.2f}%{{opacity:1}}{step:.2f}%,100%{{opacity:0}}}}"
           f".n{{opacity:0;animation:rot {D:.1f}s infinite}}.i{{opacity:0;animation:lit {D:.1f}s infinite}}")
    css += "".join(f".n{i},.i{i}{{animation-delay:{i*per:.1f}s}}" for i in range(len(names)))
    css += "@media (prefers-reduced-motion:reduce){.n,.i{animation:none!important}.n0,.i0{opacity:1}}"
    big = "".join(f'<g class="n n{i}"><text x="72" y="246" font-family="{FONT}" font-size="92" font-weight="800" fill="{name_c}" letter-spacing="-3">{esc(t[1])}</text>'
                  f'{lines(t[4], 74, 296, 64, 19, ink2, 25, 2)}</g>' for i, t in enumerate(names))
    grid = ""
    for i, t in enumerate(names):
        x, y = 808 + (i % 4) * 104, 112 + (i // 4) * 104
        grid += (f'<rect x="{x}.5" y="{y}.5" width="87" height="87" rx="20" fill="{tile_off}" stroke="{bd}"/>{icon(t[7], x+26, y+26, 36, ico_off, 1.6)}'
                 f'<g class="i i{i}"><rect x="{x}" y="{y}" width="88" height="88" rx="20" fill="{tile_on}"/>{icon(t[7], x+26, y+26, 36, "#ffffff", 1.6)}</g>')
    mark = (f'<rect x="72.5" y="56.5" width="51" height="51" rx="14" fill="#fff" stroke="{bd}"/><image href="data:image/png;base64,{LOGO}" x="81.4" y="65.4" width="33.3" height="33.3"/>'
            if L else logo(72, 56, 52))
    body = f'''<style>{css}</style>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="{bg}" stroke="{bd}"/>
{mark}<text x="138" y="92" font-family="{FONT}" font-size="30" font-weight="700" fill="{ink}" letter-spacing="-.6">matily <tspan fill="{"#14604a" if L else "#6fe0b0"}" font-weight="500">labs</tspan></text>
<text x="74" y="158" font-family="{FONT}" font-size="30" font-weight="500" fill="{ink3}">We build</text>
{big}
{pills(["14 tools", "Apps", "Add-ons", "Python packages"], 72, 346, bd, ink)}
{grid}'''
    return svg(W, H, body, "Matily Labs builds free, open-source software: " + ", ".join(t[1] for t in names) + " and more")
def promise(pal):
    W, H = 896, 92
    p = PAL[pal]
    items = [("No ads", "Not in any tool."), ("No paywall", "No paid tier."), ("No tracking", "No accounts."), ("No black boxes", "All code is public.")]
    body = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{p["card"]}" stroke="{p["line"]}"/>'
    for i, (a, b) in enumerate(items):
        x = 28 + i * 216
        body += (f'<circle cx="{x+12}" cy="46" r="12" fill="none" stroke="{p["ink3"]}"/><path d="M{x+7} 41l10 10M{x+17} 41l-10 10" stroke="{p["ink3"]}" stroke-width="1.8" stroke-linecap="round"/>'
                 f'<text x="{x+34}" y="42" font-family="{FONT}" font-size="15.5" font-weight="700" fill="{p["ink"]}">{a}</text>'
                 f'<text x="{x+34}" y="61" font-family="{FONT}" font-size="13" fill="{p["ink3"]}">{b}</text>')
    return svg(W, H, body, "No ads, no paywall, no tracking, no black boxes")


def write(path, s):
    path.parent.mkdir(parents=True, exist_ok=True); path.write_text(s, encoding="utf8", newline="\n")
for old in OUT.glob("*.svg"):
    old.unlink()
for pal in ("light", "dark"):
    write(OUT / f"hero-{pal}.svg", hero(pal))
    write(OUT / f"promise-{pal}.svg", promise(pal))
    for t in T:
        write(OUT / f"card-{t[0]}-{pal}.svg", card(t, pal, "plain"))
    for i in FEATURED:
        write(OUT / f"feat-{i}-{pal}.svg", feat(BY[i], pal, "plain"))

# ---------------------------------------------------------------- README
def pic(name, alt, width):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{RAW}{name}-dark.svg">'
            f'<img src="{RAW}{name}-light.svg" alt="{esc(alt)}" width="{width}"></picture>')
B = "https://img.shields.io"
def button(label, color, logo_, href):
    return f'<a href="{href}"><img alt="{label}" src="{B}/badge/{label.replace(" ", "_")}-{color}?style=for-the-badge&logo={logo_}&logoColor=white"></a>'
live = "\n  ".join([
    f'<a href="https://github.com/riponcm?tab=repositories"><img alt="GitHub stars" src="{B}/github/stars/riponcm?affiliations=OWNER&style=flat-square&label=GitHub%20stars&color=14604a"></a>',
    f'<a href="https://pypistats.org/packages/projectmem"><img alt="projectmem downloads per month" src="{B}/pypi/dm/projectmem?style=flat-square&label=projectmem%20downloads&color=14604a"></a>',
    f'<a href="https://matily.org/#software"><img alt="14 tools" src="{B}/badge/tools-14-14604a?style=flat-square"></a>',
    f'<a href="https://matily.org/#about"><img alt="Free" src="{B}/badge/price-free-14604a?style=flat-square"></a>'])
feats = "\n  ".join(f'<a href="{BY[i][5]}">{pic("feat-" + i, BY[i][1] + ": " + BY[i][4], "32.5%")}</a>' for i in FEATURED)
stars = "\n  ".join(f'<a href="https://github.com/{BY[i][6]}"><img alt="{BY[i][1]} GitHub stars" src="{B}/github/stars/{BY[i][6]}?style=flat-square&label={BY[i][1]}&color=14604a"></a>' for i in FEATURED)
shelves = ""
for s in SHELVES:
    cards = "\n  ".join(f'<a href="{t[5]}">{pic("card-" + t[0], t[1] + ": " + t[4], "49%")}</a>' for t in T if t[2] == s)
    shelves += f"### {s}\n\n<p>\n  {cards}\n</p>\n\n"
readme = f'''<p align="center">
  <a href="https://matily.org">{pic("hero", "Matily Labs builds free, open-source software", "100%")}</a>
</p>

<p align="center">
  {button("matily.org", "14604a", "googlechrome", "https://matily.org")}
  {button("YouTube", "15181b", "youtube", "https://www.youtube.com/@matilylabs")}
  {button("Contact", "15181b", "maildotru", "mailto:support@matily.org")}
</p>

<p align="center">
  {live}
</p>

## Software should work for you—not watch you

**Matily Labs** is a non-profit software studio building free, open-source, privacy-first tools for creators, developers, researchers, and everyday users. Our software favors local processing, transparent code, and useful free features over tracking, lock-in, and subscriptions.

<p align="center">
  {pic("promise", "No ads, no paywall, no tracking, no black boxes", "100%")}
</p>

## Most popular

<p align="center">
  {feats}
</p>

<p align="center">
  {stars}
</p>

## All 14 tools

{shelves}## Start exploring

Visit **[matily.org](https://matily.org)** for screenshots, downloads, documentation, and web apps. The product source repositories currently remain under their established GitHub owners while the Matily Labs organization grows.

Have an idea, found a bug, or want to contribute? Open an issue in the relevant project repository or email **[support@matily.org](mailto:support@matily.org)**.

<p align="center">
  <sub>© 2026 Matily · Salt Lake City, UT · Free · open source · no ads</sub>
</p>
'''
write(ROOT / "profile" / "README.md", readme)
n = sum(1 for _ in OUT.glob("*.svg"))
print("ok:", n, "svg files,", sum(f.stat().st_size for f in OUT.glob("*.svg")), "bytes; README", len(readme), "chars")
