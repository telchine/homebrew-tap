"""Banner for homebrew-tap, in the telchine drawing-sheet style.

python3 draw.py <Geist.woff2> <GeistMono.woff2> <out dir> <agent-p2p/.github/assets> reuses the agent-p2p drawing helpers.
"""
import sys
sys.path.insert(0, sys.argv[4])
import draw
from draw import BG, t, line, label_gap, sheet, title_block, svg, SANS, CENTRE


def stroke(d, w=2.5, fill=BG, op=1, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="#fff" stroke-width="{w}" stroke-opacity="{op}" stroke-linejoin="round" {extra}/>'


def balloon(x, y, n, lx, ly):
    return line(x, y, lx, ly, 1, 0.8) + f'<circle cx="{lx}" cy="{ly}" r="3" fill="#fff"/>' + \
        f'<circle cx="{x}" cy="{y}" r="13" fill="{BG}" stroke="#fff" stroke-width="1.5"/>' + t(x, y + 4.5, n, 12, anchor="middle")


def tap():
    s = []
    cx = 330
    # wall, hatched
    s.append(f'<rect x="86" y="150" width="22" height="250" fill="url(#h)"/>' + line(108, 150, 108, 400, 2))
    # shank and nut
    s.append(stroke("M108 246H236V282H108Z", 2))
    s.append(stroke("M150 236H176V292H150Z", 2))
    # faucet body
    s.append(stroke("M236 230H392Q412 230 412 256Q412 282 392 284H236Z", 3))
    s.append(line(236, 257, 412, 257, 1, 0.55, CENTRE))
    # collar and handle
    s.append(stroke(f"M{cx-22} 230V214H{cx+22}V230", 2.5))
    s.append(stroke(f"M{cx-14} 214L{cx-30} 86Q{cx-30} 70 {cx-14} 70H{cx+14}Q{cx+30} 70 {cx+30} 86L{cx+14} 214Z", 3))
    s.append(f'<rect x="{cx-26}" y="96" width="52" height="34" fill="url(#h)"/>')
    s.append(f'<text transform="translate({cx+5} 205) rotate(-90)" font-family="{draw.MONO}" font-size="11" font-weight="500" fill="#fff" letter-spacing="2.6">TELCHINE</text>')
    s.append(line(cx, 50, cx, 76, 1.1, 0.6, CENTRE) + line(cx, 210, cx, 244, 1.1, 0.6, CENTRE))
    # spout
    sx = 372
    s.append(stroke(f"M{sx-12} 284V318L{sx-17} 332H{sx+17}L{sx+12} 318V284", 2.5))
    # drops
    for y, r in ((356, 6), (384, 5)):
        s.append(f'<path d="M{sx} {y-r*2.2}Q{sx+r} {y-r*0.4} {sx+r} {y}A{r} {r} 0 0 1 {sx-r} {y}Q{sx-r} {y-r*0.4} {sx} {y-r*2.2}Z" fill="#fff"/>')
    # glass with beer and foam
    gt, gb, wt, wb = 410, 532, 78, 60
    s.append(f'<clipPath id="glass"><path d="M{sx-wt} {gt}L{sx-wb} {gb}H{sx+wb}L{sx+wt} {gt}Z"/></clipPath>')
    s.append(f'<g clip-path="url(#glass)"><rect x="{sx-90}" y="{gt+30}" width="180" height="{gb-gt}" fill="url(#h)" opacity="0.45"/>')
    for bx, by, br in ((-50, 438, 13), (-26, 432, 15), (0, 436, 14), (24, 431, 15), (50, 437, 13), (-62, 446, 9), (64, 446, 9)):
        s.append(f'<circle cx="{sx+bx}" cy="{by}" r="{br}" fill="{BG}" stroke="#fff" stroke-width="1.6"/>')
    s.append(f'<rect x="{sx-90}" y="{gt-40}" width="180" height="{gt-gt+42}" fill="{BG}"/></g>')
    s.append(stroke(f"M{sx-wt} {gt}L{sx-wb} {gb}H{sx+wb}L{sx+wt} {gt}", 3, "none"))
    s.append(line(sx - wb + 6, gb - 10, sx + wb - 6, gb - 10, 1.2, 0.7))
    s.append(line(sx, 296, sx, gb + 20, 1.1, 0.6, CENTRE))
    # dimension: one pint
    dx = sx + wt + 34
    s += [line(sx + wt + 8, gt, dx + 10, gt, 1, 0.7), line(sx + wb + 8, gb, dx + 10, gb, 1, 0.7)]
    s.append(f'<line x1="{dx}" y1="{gt}" x2="{dx}" y2="{gb}" stroke="#fff" stroke-width="1.2" marker-start="url(#ar)" marker-end="url(#ar)"/>')
    s.append(f'<rect x="{dx-9}" y="{(gt+gb)/2-34}" width="18" height="68" fill="{BG}"/>')
    s.append(f'<text transform="translate({dx+4} {(gt+gb)/2+26}) rotate(-90)" font-family="{draw.MONO}" font-size="10.5" font-weight="500" fill="#fff" letter-spacing="1.6">1 PINT</text>')
    # callouts
    s.append(balloon(236, 110, "1", cx - 26, 140))
    s.append(balloon(478, 300, "2", sx + 16, 326))
    s.append(balloon(220, 474, "3", sx - wt + 10, 474))
    s.append(balloon(520, 404, "4", sx + 44, 428))
    s.append(t(64, 84, "FIG. 1 · ON TAP", 11, op=0.75, ls=2.4))
    return "".join(s)


def banner():
    W, H = 1200, 600
    b = sheet(W, H, 6, 3)
    b.append(tap())
    X = 640
    b.append(t(X, 112, "DWG. TEL-003 · FIG. 1", 12, op=0.75, ls=2.4))
    b.append(t(X - 4, 196, "homebrew-tap", 76, SANS, 600, ls=-3))
    b.append(line(X, 216, X, 240, 1.2, 0.8) + line(X + 454, 216, X + 454, 240, 1.2, 0.8))
    b.append(f'<line x1="{X}" y1="230" x2="{X+454}" y2="230" stroke="#fff" stroke-width="1.2" marker-start="url(#ar)" marker-end="url(#ar)"/>')
    b.append(label_gap(X + 227, 234, "FRESH BUILDS", 11, 120))
    for i, s in enumerate(["Telchine tools, poured as prebuilt binaries", "for macOS and Linux. No Rust, no compiling.", "Each release tops up its own formula."]):
        b.append(t(X, 286 + i * 26, s, 17.5, SANS, 400, op=0.92))
    b.append(t(X, 410, "NOTES", 11, op=0.75, ls=2.4))
    b.append(line(X, 418, X + 230, 418, 1, 0.6))
    for i, s in enumerate(["1. BREW TAP.", "2. BREW INSTALL.", "3. YOUR MACHINE.", "4. BREW UPGRADE."]):
        b.append(t(X, 440 + i * 21, s.replace(" ", "&#160;"), 12.5, op=0.95, ls=0.6))
    title_block(b, 900, 440, W - 36, H - 36, "homebrew-tap", "TEL-003", "1 OF 1")
    return svg(W, H, b)


draw.HERE = sys.argv[3]
draw.render("banner", banner(), sys.argv[1:3])
