"""Banner for homebrew-tap, in the telchine drawing-sheet style.

python3 draw.py <Geist.woff2> <GeistMono.woff2> <out dir> <agent-p2p/.github/assets> reuses the agent-p2p drawing helpers.
"""
import sys
sys.path.insert(0, sys.argv[4])
import draw
from draw import t, line, label_gap, node, relay, sheet, title_block, svg, SANS, CENTRE

def banner():
    W, H = 1200, 600
    b = sheet(W, H, 6, 3)
    tx, mx, ny, r = 190, 500, 372, 92
    cx = (tx + mx) / 2
    b.append(t(64, 84, "FIG. 1 · A TAP", 11, op=0.75, ls=2.4))
    b.append(relay(cx, 150, 190, 56, "RELEASE", "TAG v*"))
    b.append(line(cx - 70, 178, tx + 18, ny - r + 10, 1.4, 0.8, "10 6", "end"))
    b.append(t(cx - 118, 236, "FORMULA", 9.5, op=0.75, anchor="end", ls=1.6))
    b.append(line(tx - r - 30, ny, mx + r + 24, ny, 1.2, 0.7, CENTRE))
    b.append(line(tx + r + 6, ny, mx - r - 6, ny, 2.5, 1, None, "end"))
    b.append(label_gap(cx, ny - 18, "BREW INSTALL", 11))
    b.append(t(cx, ny + 26, "ONE LINE", 10, op=0.7, anchor="middle", ls=2))
    b.append(node(tx, ny, r, "TAP", "formulas", "telchine/tap"))
    b.append(node(mx, ny, r, "BIN", "your mac", "macos · linux"))
    yd = ny + r + 46
    b += [line(tx, ny + r + 26, tx, yd + 12, 1.2, 0.8), line(mx, ny + r + 26, mx, yd + 12, 1.2, 0.8)]
    b.append(line(tx, yd, mx, yd, 1.2, 1, None, "start end"))
    b.append(label_gap(cx, yd - 3, "NO RUST NEEDED", 10.5, 140))

    X = 640
    b.append(t(X, 112, "DWG. TEL-003 · FIG. 1", 12, op=0.75, ls=2.4))
    b.append(t(X - 4, 196, "homebrew-tap", 76, SANS, 600, ls=-3))
    b.append(t(X, 250, "Homebrew formulas for telchine tools.", 21, SANS, 500))
    for i, s in enumerate(["Prebuilt binaries for macOS and Linux.", "Each release updates its formula here", "by itself. Nothing to edit by hand."]):
        b.append(t(X, 292 + i * 25, s, 16.5, SANS, 400, op=0.88))
    b.append(t(X, 410, "NOTES", 11, op=0.75, ls=2.4))
    b.append(line(X, 418, X + 230, 418, 1, 0.6))
    for i, s in enumerate(["1. BREW INSTALL.", "2. AGENT-P2P INSTALL.", "3. BREW UPGRADE.", "4. KEEP WORKING."]):
        b.append(t(X, 440 + i * 21, s.replace(" ", "&#160;"), 12.5, op=0.95, ls=0.6))
    title_block(b, 900, 440, W - 36, H - 36, "homebrew-tap", "TEL-003", "1 OF 1")
    return svg(W, H, b)

draw.HERE = sys.argv[3]
draw.render("banner", banner(), sys.argv[1:3])
