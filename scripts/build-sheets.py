#!/usr/bin/env python3
"""Build the drawing-set assets of the organization profile.

Writes into profile/assets/:
  sheet-a001-<locale>-<theme>.svg        hero sheet (A-001)
  install-<kind>-<locale>-<theme>.svg    install tabs (store, desktop, container)
  sheet-a200-<locale>-<theme>.svg        flow sheet (A-200)
  detail-<n>-<theme>.png                 zoomed screenshot details (A-100)

All lettering is converted to SVG paths, so the sheets look the same on every
system. Latin and Cyrillic use osifont (ISO 3098 lettering, scripts/fonts);
CJK falls back to Noto Sans CJK (set NOTO_CJK to the .ttc path if fc-match
cannot find it).

Usage: python3 scripts/build-sheets.py [--only svg|png] [--locale en ...]
Requires: fonttools, Pillow (scripts/requirements.txt).
"""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sheet_strings import CJK_FACE, LOCALES, S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "profile" / "assets"
OSIFONT = ROOT / "scripts" / "fonts" / "osifont-lgpl3fe.ttf"

ORG = "HagiCode-org"
VERSION = "Desktop Stable v0.1.91"
ISSUED = "2026-12-21"

THEMES = {
    "light": {"bg": "#FFFFFF", "line": "#0060CC", "text": "#0060CC", "accent": "#0080FF", "faint": "#8AA9D6", "red": "#D7263D", "tint": "#0080FF", "tint_op": 0.07},
    "dark": {"bg": "#0B2A4A", "line": "#00D4FF", "text": "#EAF6FF", "accent": "#00D4FF", "faint": "#3F7DA3", "red": "#FF5C6E", "tint": "#00D4FF", "tint_op": 0.08},
}


# ---------------------------------------------------------------- lettering

def find_cjk():
    env = os.environ.get("NOTO_CJK")
    if env:
        return env
    try:
        out = subprocess.run(["fc-match", "-f", "%{file}", "Noto Sans CJK SC"], capture_output=True, text=True, check=True).stdout.strip()
        if out.lower().endswith((".ttc", ".otf", ".ttf")) and "CJK" in out:
            return out
    except (OSError, subprocess.CalledProcessError):
        pass
    sys.exit("Noto Sans CJK not found: install it or set NOTO_CJK")


class Face:
    def __init__(self, path, index=None, location=None):
        self.font = TTFont(path, fontNumber=index) if index is not None else TTFont(path)
        self.gs = self.font.getGlyphSet(location=location) if location else self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upm = self.font["head"].unitsPerEm

    def has(self, ch):
        return ord(ch) in self.cmap

    def adv(self, ch):
        return self.gs[self.cmap[ord(ch)]].width / self.upm


def fmt(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


ZWSP = "\u200b"  # zero-width space: preferred break point in CJK strings
SHY = "\u00ad"  # soft hyphen: a break point that shows "-" only when used
CJK_RE = re.compile(r"[\u3000-\u30ff\u3400-\u9fff\uac00-\ud7af\uff00-\uffef]")


# osifont draws lowercase Cyrillic з (afii10073) 1295 units tall, well above its
# x-height of about 1060, so it reads as a capital З. Squash it to x-height.
GLYPH_HEIGHT_FIX = {"afii10073": 1060 / 1295}


class Letterer:
    """Turns strings into filled SVG paths, osifont first, Noto CJK second."""

    CJK_SCALE = 0.9  # ideographs are optically larger than osifont capitals

    def __init__(self, cjk_path, cjk_index):
        self.osi = Face(OSIFONT)
        self.cjk = Face(cjk_path, cjk_index, {"wght": 450})
        self.fallbacks = set()

    def pick(self, ch):
        if not CJK_RE.match(ch) and self.osi.has(ch):
            return self.osi, 1.0
        if not CJK_RE.match(ch) and ch != " ":
            self.fallbacks.add(ch)
        return self.cjk, self.CJK_SCALE

    def width(self, s, size, track=0.0):
        s = s.replace(SHY, "").replace(ZWSP, "")
        w = 0.0
        for ch in s:
            face, k = self.pick(ch)
            w += face.adv(ch) * size * k + track
        return w - (track if s else 0)

    def path_d(self, s, x, y, size, track=0.0):
        s = s.replace(SHY, "").replace(ZWSP, "")
        parts = []
        for ch in s:
            face, k = self.pick(ch)
            sc = size * k / face.upm
            if ch != " ":
                pen = SVGPathPen(face.gs, ntos=fmt)
                gname = face.cmap[ord(ch)]
                ys = sc * GLYPH_HEIGHT_FIX.get(gname, 1.0)
                face.gs[gname].draw(TransformPen(pen, (sc, 0, 0, -ys, x, y)))
                parts.append(pen.getCommands())
            x += face.adv(ch) * size * k + track
        return "".join(parts)

    def tokens(self, s):
        if ZWSP in s:  # explicit break hints: break only there and at spaces
            return [p for p in re.split(r"(\u200b|\s+)", s) if p]
        return re.findall(r"[\u3000-\u30ff\u3400-\u9fff\uff00-\uffef]|\u00ad|[^\s\u00ad\u3000-\u30ff\u3400-\u9fff\uff00-\uffef]+|\s+", s)

    def greedy(self, s, size, maxw):
        lines, cur = [], ""
        no_start = set("，。、：；！？）」』〉》,.:;!?)")
        for tok in self.tokens(s):
            trial = cur + tok
            if cur and not tok.isspace() and tok not in (SHY, ZWSP) and tok[0] not in no_start and self.width(trial.strip(), size) > maxw:
                lines.append(cur[:-1].strip() + "-" if cur.endswith(SHY) else cur.strip())
                cur = tok.lstrip()
            else:
                cur = trial
        if cur.strip():
            lines.append(cur.strip())
        return [l.replace(SHY, "").replace(ZWSP, "") for l in lines]

    def wrap(self, s, size, maxw):
        """Greedy wrap, then narrow the measure while the line count holds, so lines come out balanced."""
        lines = self.greedy(s, size, maxw)
        lo, hi = maxw / max(len(lines), 1) * 0.8, maxw
        while hi - lo > 2:
            mid = (lo + hi) / 2
            if len(self.greedy(s, size, mid)) == len(lines):
                hi = mid
            else:
                lo = mid
        return self.greedy(s, size, hi)

    def fit(self, s, maxw, sizes, max_lines=1):
        """Largest size from `sizes` at which `s` fits in `max_lines` lines of `maxw`."""
        for size in sizes:
            lines = self.wrap(s, size, maxw) if max_lines > 1 else [s]
            if len(lines) <= max_lines and all(self.width(l, size) <= maxw for l in lines):
                return size, lines
        raise SystemExit(f"text does not fit {maxw}px in {max_lines} line(s): {s!r}")


# ---------------------------------------------------------------- SVG sheet

class Sheet:
    def __init__(self, w, h, theme, L, title, ground=True):
        self.w, self.h, self.t, self.L, self.title = w, h, THEMES[theme], L, title
        self.ground = ground
        self.parts = []
        self.style = ""

    def add(self, s):
        self.parts.append(s)

    def rect(self, x, y, w, h, stroke=None, sw=2, fill="none", dash=None, op=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o = f' fill-opacity="{op}"' if op is not None else ""
        self.add(f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" fill="{fill}"{o} stroke="{stroke or self.t["line"]}" stroke-width="{sw}"{d}/>')

    def line(self, x1, y1, x2, y2, stroke=None, sw=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{fmt(x1)}" y1="{fmt(y1)}" x2="{fmt(x2)}" y2="{fmt(y2)}" stroke="{stroke or self.t["line"]}" stroke-width="{sw}"{d}/>')

    def arrowhead(self, x, y, dx, dy, color=None, length=12, half=4):
        """Slender drafting arrowhead with its tip at (x, y), pointing along (dx, dy)."""
        n = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / n, dy / n
        bx, by = x - ux * length, y - uy * length
        px, py = -uy * half, ux * half
        self.add(f'<path d="M{fmt(x)} {fmt(y)}L{fmt(bx + px)} {fmt(by + py)}L{fmt(bx - px)} {fmt(by - py)}Z" fill="{color or self.t["line"]}"/>')

    def arrow(self, x1, y1, x2, y2, color=None, sw=2, both=False):
        self.line(x1, y1, x2, y2, stroke=color, sw=sw)
        self.arrowhead(x2, y2, x2 - x1, y2 - y1, color)
        if both:
            self.arrowhead(x1, y1, x1 - x2, y1 - y2, color)

    def text(self, s, x, y, size, color=None, anchor="start", weight=0.0, track=0.0):
        w = self.L.width(s, size, track)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        d = self.L.path_d(s, x, y, size, track)
        c = color or self.t["text"]
        st = f' stroke="{c}" stroke-width="{weight}" stroke-linejoin="round"' if weight else ""
        self.add(f'<path d="{d}" fill="{c}"{st}/>')
        return w

    def lines(self, lines, x, y, size, lh, **kw):
        for i, l in enumerate(lines):
            self.text(l, x, y + i * lh, size, **kw)

    def frame(self):
        self.rect(5, 5, self.w - 10, self.h - 10, sw=1.2)
        self.rect(11, 11, self.w - 22, self.h - 22, sw=2.6)

    def chip(self, s, x, y, size=22, h=40, sw=2, dash=None, color=None):
        w = self.L.width(s, size) + 24
        self.rect(x, y, w, h, stroke=color, sw=sw, dash=dash, fill=self.t["tint"], op=self.t["tint_op"])
        self.text(s, x + 12, y + h / 2 + size * 0.36, size)
        return w

    def stamp(self, s, cx, cy, maxw, sizes=(26, 24, 22), angle=-5, animate=False, right=None):
        """Rubber stamp with words; centred on cx, or with its right edge at `right`."""
        for size in sizes:
            track = size * 0.08
            w = self.L.width(s, size, track) + 28
            if w <= maxw:
                break
        else:
            raise SystemExit(f"stamp does not fit {maxw}px: {s!r}")
        if right is not None:
            cx = right - w / 2
        h = size + 26
        x, y = cx - w / 2, cy - h / 2
        red = self.t["red"]
        inner = (
            f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" fill="none" stroke="{red}" stroke-width="3"/>'
            f'<rect x="{fmt(x + 4.5)}" y="{fmt(y + 4.5)}" width="{fmt(w - 9)}" height="{fmt(h - 9)}" fill="none" stroke="{red}" stroke-width="1.2"/>'
        )
        tx = cx - (w - 28) / 2
        d = self.L.path_d(s, tx, cy + size * 0.36, size, track)
        inner += f'<path d="{d}" fill="{red}" stroke="{red}" stroke-width="0.6"/>'
        cls = ' class="press"' if animate else ""
        self.add(f'<g transform="rotate({angle} {fmt(cx)} {fmt(cy)})"><g{cls}>{inner}</g></g>')
        if animate:
            self.style = (
                "<style>.press{transform-box:fill-box;transform-origin:center;animation:press .45s cubic-bezier(.2,.9,.3,1) .5s both}"
                "@keyframes press{from{transform:scale(1.2)}to{transform:scale(1)}}"
                "@media (prefers-reduced-motion:reduce){.press{animation:none}}</style>"
            )

    def title_block(self, cells, y, h=44, right=None, size=22):
        right = right if right is not None else self.w - 34
        widths = [self.L.width(c, size) + 24 for c in cells]
        x = right - sum(widths)
        self.rect(x, y, sum(widths), h, sw=2)
        for c, w in zip(cells, widths):
            self.text(c, x + 12, y + h / 2 + size * 0.36, size)
            x += w
            if x < right - 1:
                self.line(x, y, x, y + h, sw=1.2)
        return right - sum(widths)

    def svg(self):
        title = self.title.replace("&", "&amp;").replace("<", "&lt;")
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img">'
            f"<title>{title}</title>{self.style}"
            + (f'<rect width="{self.w}" height="{self.h}" fill="{self.t["bg"]}"/>' if self.ground else "")
            + "".join(self.parts) + "</svg>\n"
        )


# ---------------------------------------------------------------- A-001 hero

def hero(loc, theme, L):
    s = S[loc]
    W, H = 740, 502
    sh = Sheet(W, H, theme, L, f'HagiCode. {s["subtitle"]}.')
    sh.frame()
    x0, x1 = 34, 706

    sh.text("HagiCode", x0, 90, 64, weight=1.6)
    size, _ = L.fit(s["subtitle"], x1 - x0, (26, 25, 24, 23, 22))
    sh.text(s["subtitle"], x0, 134, size)
    sh.stamp(s["stamp_use"], 0, 62, 300, sizes=(26, 24, 22), animate=True, right=x1 - 6)

    # Agent CLI inlets feeding the workbench from above.
    sh.text(s["clis"], x0, 180, 22, color=sh.t["text"])
    bx, by, bh = x0, 194, 42
    bar_y = 270
    for name in ["Claude Code", "Codex", "GitHub Copilot", "OpenCode"]:
        w = sh.chip(name, bx, by, size=22, h=bh)
        cx = bx + w / 2
        sh.arrow(cx, by + bh, cx, bar_y, sw=1.6)
        bx += w + 14
    sh.text(s["more"], bx + 2, by + bh / 2 + 8, 22)

    # The workbench: four bays, one per stage.
    bay = (x1 - x0) / 4
    bar_h = 88
    sh.rect(x0, bar_y, x1 - x0, bar_h, sw=2.6, fill=sh.t["tint"], op=sh.t["tint_op"])
    for i, note in enumerate(s["notes"]):
        bx = x0 + i * bay
        if i:
            sh.line(bx, bar_y, bx, bar_y + bar_h, sw=1.2, dash="6 5")
        size, lines = L.fit(note, bay - 18, (22,), max_lines=3)
        lh = size * 1.22
        top = bar_y + bar_h / 2 - (len(lines) - 1) * lh / 2 + size * 0.36
        for j, l in enumerate(lines):
            sh.text(l, bx + bay / 2, top + j * lh, size, anchor="middle")

    # Dimension string: the four stages.
    dim_y = 424
    for i in range(5):
        x = x0 + i * bay
        sh.line(x, bar_y + bar_h + 6, x, dim_y + 10, sw=1.2)
    sh.line(x0, dim_y, x1, dim_y, sw=1.6)
    for i, stage in enumerate(s["stages"]):
        a, b = x0 + i * bay, x0 + (i + 1) * bay
        sh.arrowhead(a, dim_y, -1, 0)
        sh.arrowhead(b, dim_y, 1, 0)
        size, _ = L.fit(stage, bay - 16, (32, 30, 28, 26))
        sh.text(stage, (a + b) / 2, dim_y - 14, size, anchor="middle", weight=0.9)

    sh.title_block([ORG, VERSION, ISSUED, "A-001"], 444)
    return sh.svg()


# ---------------------------------------------------------------- install tabs

def install_tab(loc, theme, kind, L):
    title, platform, req, cta = S[loc]["install"][kind]
    W, H = 360, 184
    sh = Sheet(W, H, theme, L, f"{title}: {platform}, {req}. {cta}.", ground=False)
    t = sh.t
    psize, _ = L.fit(platform, W - 70, (22,))
    tab_w = L.width(platform, psize) + 28
    top = 42
    d = f"M6 {top}V8H{fmt(6 + tab_w)}L{fmt(6 + tab_w + 18)} {top}H{W - 6}V{H - 6}H6Z"
    sh.add(f'<path d="{d}" fill="{t["bg"]}"/>')
    sh.add(f'<path d="{d}" fill="{t["tint"]}" fill-opacity="{t["tint_op"]}" stroke="{t["line"]}" stroke-width="2.4" stroke-linejoin="round"/>')
    sh.text(platform, 20, 33, psize)
    size, _ = L.fit(title, W - 40, (38, 36, 34, 32, 30))
    sh.text(title, 20, 90, size, weight=1.0)
    sh.text(req, 20, 126, 24)
    w = sh.text(cta, 20, 164, 26, color=t["line"], weight=0.5)
    sh.line(20, 171, 20 + w, 171, sw=1.6)
    sh.arrow(20 + w + 12, 155, 20 + w + 56, 155, sw=2)
    return sh.svg()


# ---------------------------------------------------------------- A-200 flow

def flow(loc, theme, L):
    s = S[loc]
    st = s["status"]
    W = 740
    x0, x1 = 34, 706
    dim_x, cx = 46, 236
    span = x1 - cx
    q_size, q_lines = L.fit(s["question"], span, (22,), max_lines=2)
    lh = 27
    # Row heights: dispatch, Command View wall, one answered question, accept and commit.
    rows = [140, 60 + 3 * 40 + 2 * 10 + 22, 60 + len(q_lines) * lh + 12 + 2 * 40 + 12 + 14 + lh, 196]
    top = 118
    H = top + sum(rows) + 84
    sh = Sheet(W, H, theme, L, f'{s["example"]}: {" → ".join(s["stages"])}.')
    t = sh.t
    sh.frame()

    size, _ = L.fit(s["example"], x1 - x0, (30, 28, 26, 24, 22))
    sh.text(s["example"], x0, 70, size, weight=0.9)
    sh.line(x0, 86, x1, 86, sw=3)
    sh.line(x0, 92, x1, 92, sw=1)

    c, sw = t["line"], 2
    y = top
    for i, hgt in enumerate(rows):
        sh.line(dim_x - 10, y, cx - 14, y, stroke=c, sw=1)
        sh.line(dim_x, y, dim_x, y + hgt, stroke=c, sw=1.6)
        sh.arrowhead(dim_x, y, 0, -1, c)
        sh.arrowhead(dim_x, y + hgt, 0, 1, c)
        size, _ = L.fit(s["stages"][i], cx - dim_x - 30, (30, 28, 26, 24, 22))
        sh.text(s["stages"][i], dim_x + 16, y + 42, size, weight=0.9)
        note_size, _ = L.fit(s["notes"][i], span, (22,))
        sh.text(s["notes"][i], cx, y + 40, note_size)
        if i == 0:
            # One dispatch point fans out to three sessions that start together.
            rail, r1 = y + 64, y + 84
            sh.add(f'<circle cx="{fmt(cx + 6)}" cy="{fmt(rail)}" r="6" fill="{c}"/>')
            bx, centres = cx + 30, []
            for task in s["tasks"]:
                w = sh.chip(task, bx, r1, sw=sw)
                centres.append(bx + w / 2)
                bx += w + 18
            if bx - 18 > x1:
                raise SystemExit(f"{loc}: dispatch row overflows ({bx:.0f})")
            sh.line(cx + 6, rail, centres[-1], rail, sw=1.6)
            for mx in centres:
                sh.arrow(mx, rail, mx, r1, sw=1.6)
        elif i == 1:
            # Command View: six live tiles, two waiting for an answer.
            gap_w, gap, th = 12, 10, 40
            tw = (span - gap_w) / 2
            needs = {1, 4}
            for k in range(6):
                tx = cx + (k % 2) * (tw + gap_w)
                ty = y + 60 + (k // 2) * (th + gap)
                label = st["needs"] if k in needs else st["running"]
                lsize, _ = L.fit(label, tw - 24, (22,))
                if k in needs:
                    sh.rect(tx, ty, tw, th, sw=3, fill=t["tint"], op=t["tint_op"] * 3)
                    sh.text(label, tx + 12, ty + th / 2 + lsize * 0.36, lsize, weight=0.6)
                else:
                    sh.rect(tx, ty, tw, th, sw=1.2, fill=t["tint"], op=t["tint_op"])
                    sh.text(label, tx + 12, ty + th / 2 + lsize * 0.36, lsize)
        elif i == 2:
            # Answer one question; the chosen option carries the arrow, the other stays dashed.
            qy = y + 60 + 20
            for j, l in enumerate(q_lines):
                sh.text(l, cx, qy + j * lh, q_size)
            oy = y + 60 + len(q_lines) * lh + 12
            for j, opt in enumerate(s["options"]):
                ry = oy + j * 50
                w = sh.chip(opt, cx + 40, ry, sw=3 if j == 0 else 1.2, dash=None if j == 0 else "5 4")
                if cx + 40 + w > x1:
                    raise SystemExit(f"{loc}: option overflows: {opt!r}")
                if j == 0:
                    sh.arrow(cx, ry + 20, cx + 34, ry + 20, sw=2)
            ay = oy + 2 * 50 + 12
            msg = s["answered"].format(answer=s["options"][0])
            msize, _ = L.fit(msg, span, (22,))
            sh.text(msg, cx, ay + 8, msize)
        else:
            r1 = y + 60
            w = sh.chip(st["completed"], cx, r1, sw=sw)
            sh.stamp(s["stamp_built"], (cx + w + 24 + x1) / 2, r1 + 22, x1 - cx - w - 30, sizes=(26, 24, 23, 22), angle=-4)
            r2 = r1 + 76
            sep = "：" if loc in CJK_FACE else ": "
            label = s["super_commit"] + sep + s["per_repo"]
            size, _ = L.fit(label, span, (22,))
            sh.text(label, cx, r2, size, weight=0.4)
            r3 = r2 + 16
            bx = cx
            for repo in ("web", "api", "docs"):
                bw = sh.chip(repo, bx, r3, sw=sw)
                sh.line(bx + bw, r3 + 20, bx + bw + 26, r3 + 20, sw=sw)
                sh.add(f'<circle cx="{fmt(bx + bw + 34)}" cy="{fmt(r3 + 20)}" r="8" fill="{t["bg"]}" stroke="{c}" stroke-width="{sw}"/>')
                bx += bw + 70
        y += hgt
    sh.line(dim_x - 10, y, cx - 14, y, stroke=c, sw=1)

    sh.title_block([ORG, "A-200"], H - 62)
    return sh.svg()


# ---------------------------------------------------------------- A-100 details

DETAILS = [
    # (capture key, crop box (left, top, right, bottom) on the 1920x1080 capture).
    # Captures come from the hagicode.com homepage showcase
    # (repos/site, src/assets/img/home/showcase) and are copied into
    # profile/assets/source as <key>-<lang>-<theme>.avif.
    ("command-wall", (45, 85, 870, 430)),
    ("project-matrix", (55, 80, 890, 470)),
    ("git-management", (1010, 105, 1895, 660)),
    ("cadence", (630, 235, 1335, 660)),
    ("backlog", (335, 130, 1105, 700)),
    ("agent-roster", (500, 280, 1200, 665)),
]
# Screenshot language per sheet: the site shows its Chinese captures to
# zh-CN visitors and the English captures to everyone else.
DETAIL_LANGS = ("en", "zh")
SOURCE = ASSETS / "source"


def details(themes):
    from PIL import Image, ImageDraw, ImageFont
    from PIL.PngImagePlugin import PngInfo

    def rgb(h, a=255):
        h = h.lstrip("#")
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)

    font_big = ImageFont.truetype(str(OSIFONT), 40)
    font_small = ImageFont.truetype(str(OSIFONT), 26)
    out = []
    for n, (key_name, box) in enumerate(DETAILS, 1):
        for lang in DETAIL_LANGS:
            for theme in themes:
                src = SOURCE / f"{key_name}-{lang}-{theme}.avif"
                shot = Image.open(src).convert("RGB")
                crop = shot.crop(box)
                W, M = 1200, 40
                inner = W - 2 * M
                scale = inner / crop.width
                crop = crop.resize((inner, round(crop.height * scale)), Image.LANCZOS)
                kw, kh = 320, 180
                key = shot.resize((kw, kh), Image.LANCZOS)
                ky = M
                cy = ky + kh + 64
                H = cy + crop.height + M
                ks = kw / shot.width
                rx0, ry0, rx1, ry1 = (M + box[0] * ks, ky + box[1] * ks, M + box[2] * ks, ky + box[3] * ks)
                t = THEMES[theme]
                img = Image.new("RGBA", (W, H), rgb(t["bg"]))
                img.paste(key, (M, ky))
                img.paste(crop, (M, cy))
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(ov)
                d.rectangle((rx0, ry0, rx1, ry1), fill=rgb(t["tint"], 70))
                img = Image.alpha_composite(img, ov)
                d = ImageDraw.Draw(img)
                line, text = rgb(t["line"]), rgb(t["text"])
                d.rectangle((M - 1, ky - 1, M + kw, ky + kh), outline=line, width=2)
                d.rectangle((rx0, ry0, rx1, ry1), outline=line, width=3)
                # Projection lines from the marked region to the enlarged crop.
                for a, b in (((rx0, ry1), (M, cy)), ((rx1, ry1), (M + inner, cy))):
                    dash_line(d, a, b, line)
                d.rectangle((M - 2, cy - 2, M + inner + 1, cy + crop.height + 1), outline=line, width=3)
                # Detail number bubble on the key plan.
                bx, byy = rx1 + 4, ry0 - 4
                bx = min(bx, M + kw + 30)
                byy = max(byy, ky + 18)
                d.ellipse((bx - 18, byy - 18, bx + 18, byy + 18), fill=rgb(t["bg"]), outline=line, width=3)
                d.text((bx, byy + 1), str(n), font=font_small, fill=text, anchor="mm")
                # Detail tag: number over sheet.
                tx, ty, r = W - M - 56, ky + kh / 2, 52
                d.ellipse((tx - r, ty - r, tx + r, ty + r), outline=line, width=3)
                d.line((tx - r, ty, tx + r, ty), fill=line, width=2)
                d.text((tx, ty - 22), str(n), font=font_big, fill=text, anchor="mm")
                d.text((tx, ty + 24), "A-100", font=font_small, fill=text, anchor="mm")
                d.rectangle((12, 12, W - 13, H - 13), outline=line, width=3)
                d.rectangle((6, 6, W - 7, H - 7), outline=line, width=1)
                info = PngInfo()
                info.add_text("Source", f"{src.relative_to(ROOT)} crop {box} scaled {scale:.3f}; built by scripts/build-sheets.py")
                name = f"detail-{n}-{lang}-{theme}.png"
                # A 256-colour palette keeps each detail near a third of the
                # full-colour size; median cut avoids banding on the UI tints.
                img = img.convert("RGB").quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
                img.save(ASSETS / name, optimize=True, pnginfo=info)
                out.append(name)
    return out


def dash_line(d, a, b, color, dash=10, gap=7, width=2):
    (x0, y0), (x1, y1) = a, b
    n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    p = 0.0
    while p < n:
        q = min(p + dash, n)
        d.line((x0 + ux * p, y0 + uy * p, x0 + ux * q, y0 + uy * q), fill=color, width=width)
        p = q + gap


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=["svg", "png"])
    ap.add_argument("--locale", nargs="*", default=LOCALES)
    args = ap.parse_args()
    written = []
    if args.only != "png":
        cjk = find_cjk()
        for loc in args.locale:
            L = Letterer(cjk, CJK_FACE.get(loc, 2))
            for theme in THEMES:
                files = {
                    f"sheet-a001-{loc}-{theme}.svg": hero(loc, theme, L),
                    f"sheet-a200-{loc}-{theme}.svg": flow(loc, theme, L),
                }
                for kind in ("store", "desktop", "container"):
                    files[f"install-{kind}-{loc}-{theme}.svg"] = install_tab(loc, theme, kind, L)
                for name, body in files.items():
                    (ASSETS / name).write_text(body, encoding="utf-8")
                    written.append(name)
            if L.fallbacks and loc not in CJK_FACE:
                print(f"warning: {loc} letters drawn from the CJK fallback: {''.join(sorted(L.fallbacks))}", file=sys.stderr)
    if args.only != "svg":
        written += details(THEMES)
    print(f"wrote {len(written)} files to {ASSETS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
