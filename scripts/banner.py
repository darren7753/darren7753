"""Generate the animated README banner (light and dark versions).

Usage:  python3 scripts/banner.py assets
Writes assets/banner-v3-light.svg and assets/banner-v3-dark.svg.
After changing the banner, bump the version in OUT_NAME and in README.md
so browsers don't keep showing the cached old file.
"""
import sys

out = sys.argv[1]
OUT_NAME = "banner-v3-{name}.svg"
themes = {
  "light": dict(bg="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#59636e", accent="#0f766e", chip="#ffffff", chipStroke="#afb8c1", line="#8c959f", onAccent="#ffffff"),
  "dark":  dict(bg="#0d1117", border="#30363d", text="#e6edf3", muted="#9198a1", accent="#2dd4bf", chip="#161b22", chipStroke="#484f58", line="#6e7681", onAccent="#0d1117"),
}
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
chips = [("cust_id", 78, -3), ("CustomerID", 132, 2), ("id_pelanggan", 186, -1.5), ("customer no.", 240, 2.5)]
mx, my = 800, 160          # where the messy lines merge
RX = 1008                  # left edge of the customer_id box
DOTS = [(832, "staging"), (888, "int"), (944, "marts")]
PERIOD = 4                 # seconds for one packet to travel
for name, c in themes.items():
    s = []
    a = s.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-label="Mathew Darren Kusuma, Analytics Engineer and Data Analyst. Turning messy data into a single source of truth.">')
    a(f'''<style>
  .flow {{ animation: march 1s linear infinite; }}
  @keyframes march {{ to {{ stroke-dashoffset: -16; }} }}
  .chip {{ animation: jitter 3s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  @keyframes jitter {{ 0%,100% {{ translate: 0 0; }} 50% {{ translate: 0 -2px; }} }}
  .glow {{ animation: glow {PERIOD/4}s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
  @keyframes glow {{ 0% {{ opacity: .55; scale: 1; }} 100% {{ opacity: 0; scale: 1.12 1.35; }} }}
  @media (prefers-reduced-motion: reduce) {{ .flow, .chip, .glow {{ animation: none; }} .packet {{ display: none; }} }}
</style>''')
    a(f'<rect x="1" y="1" width="1198" height="318" rx="16" fill="{c["bg"]}" stroke="{c["border"]}"/>')
    # left text: 8px spacing grid, measured baseline -> next cap height (16 / 24 / 24)
    a(f'<text x="64" y="105" font-family="{MONO}" font-size="13" letter-spacing="2.5" fill="{c["accent"]}" font-weight="600">ANALYTICS ENGINEER · DATA ANALYST</text>')
    a(f'<text x="62" y="152" font-family="{SANS}" font-size="44" letter-spacing="-0.5" font-weight="700" fill="{c["text"]}">Mathew Darren Kusuma</text>')
    a(f'<text x="64" y="191" font-family="{SANS}" font-size="20" fill="{c["muted"]}">Turning messy data into a single source of truth.</text>')
    a(f'<text x="64" y="225" font-family="{SANS}" font-size="14" fill="{c["muted"]}">Jakarta, Indonesia</text>')
    a('<g transform="translate(-16 0)">')
    # messy lines into the pipeline
    paths = []
    for _, y, _r in chips:
        d = f"M740 {y} C 772 {y}, 772 {my}, {mx} {my}"
        paths.append(d)
        a(f'<path class="flow" d="{d}" fill="none" stroke="{c["line"]}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    for i, (label, y, r) in enumerate(chips):
        tl = round(len(label) * 8.4)
        a(f'<g class="chip" style="animation-delay:{-i*0.7}s"><g transform="rotate({r} 670 {y})"><rect x="600" y="{y-15}" width="140" height="30" rx="6" fill="{c["chip"]}" stroke="{c["chipStroke"]}" stroke-dasharray="3 3"/>'
          f'<text x="670" y="{y+5}" text-anchor="middle" textLength="{tl}" lengthAdjust="spacingAndGlyphs" font-family="{MONO}" font-size="14" fill="{c["muted"]}">{label}</text></g></g>')
    a(f'<text x="670" y="44" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{c["muted"]}">same field, four names</text>')
    # one continuous pipeline line that ends in an arrowhead touching the box
    a(f'<line x1="{mx}" y1="{my}" x2="{RX-3}" y2="{my}" stroke="{c["accent"]}" stroke-width="2.5"/>')
    a(f'<path d="M{RX-11} {my-7} L{RX-2} {my} L{RX-11} {my+7}" fill="none" stroke="{c["accent"]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    for x, lab in DOTS:
        a(f'<circle cx="{x}" cy="{my}" r="6" fill="{c["bg"]}" stroke="{c["accent"]}" stroke-width="2.5"/>')
        a(f'<text x="{x}" y="{my+30}" text-anchor="middle" textLength="{round(len(lab)*6.6)}" lengthAdjust="spacingAndGlyphs" font-family="{MONO}" font-size="11" fill="{c["muted"]}">{lab}</text>')
    # data packets: grey while messy, turn bright once they hit staging, vanish into the box
    for i, d in enumerate(paths):
        begin = f"{-(PERIOD - i*PERIOD/4) % PERIOD}s"
        full = d + f" H{RX-4}"
        a(f'<circle class="packet" r="4.5" fill="{c["line"]}" opacity="0">'
          f'<animateMotion dur="{PERIOD}s" begin="{begin}" repeatCount="indefinite" path="{full}" calcMode="linear"/>'
          f'<animate attributeName="fill" dur="{PERIOD}s" begin="{begin}" repeatCount="indefinite" values="{c["line"]};{c["line"]};{c["text"]};{c["text"]}" keyTimes="0;0.4;0.47;1"/>'
          f'<animate attributeName="opacity" dur="{PERIOD}s" begin="{begin}" repeatCount="indefinite" values="0;1;1;0" keyTimes="0;0.08;0.94;1"/>'
          f'</circle>')
    # the single source of truth
    a(f'<rect class="glow" x="{RX}" y="{my-22}" width="152" height="44" rx="8" fill="none" stroke="{c["accent"]}" stroke-width="2"/>')
    a(f'<rect x="{RX}" y="{my-22}" width="152" height="44" rx="8" fill="{c["accent"]}"/>')
    a(f'<text x="{RX+76}" y="{my+5}" text-anchor="middle" textLength="112" lengthAdjust="spacingAndGlyphs" font-family="{MONO}" font-size="15" font-weight="600" fill="{c["onAccent"]}">customer_id</text>')
    a(f'<text x="{RX+76}" y="{my-34}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{c["muted"]}">one definition</text>')
    a('</g>')
    a('</svg>')
    open(f"{out}/{OUT_NAME.format(name=name)}", "w").write("\n".join(s))
