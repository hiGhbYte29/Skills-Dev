"""Style-aware entry point for new method figures. Keep diagram.Figure usable by older drawings."""
from dataclasses import dataclass
from functools import lru_cache
import re
import subprocess
from xml.sax.saxutils import escape, quoteattr

from diagram import Figure as BaseFigure, tint, W
from publish import fmt, width

DEFAULT = "paper"


@dataclass(frozen=True)
class Style:
    number: str
    key: str
    name: str
    serif: bool
    ink: str
    muted: str
    first: str
    second: str
    stroke: float
    tip: int


STYLES = (
    Style("01", "paper", "Open layout", True, "#1A1D20", "#444C53", "#A3382B", "#15588C", 2.65, 13),
    Style("02", "layers", "Layered architecture", False, "#152C40", "#40576A", "#8F481F", "#006D70", 2.9, 14),
    Style("03", "panels", "Workflow panels", False, "#182737", "#455969", "#67429C", "#135C94", 3.25, 15),
    Style("04", "mono", "Monochrome line art", True, "#131313", "#444444", "#181818", "#343434", 2.4, 12),
)


def option_label(s):
    suffix = " (default)" if s.key == DEFAULT else ""
    return f"{s.number} {s.name}{suffix}"


def style_query():
    """Return a UI question. The host asks it and passes the submitted answer to Figure."""
    ordered = sorted(STYLES, key=lambda s: s.key != DEFAULT)
    return {"questions": [{
        "title": "Which style should I use? Choose one or describe your own layout.",
        "options": [option_label(s) for s in ordered],
    }]}


# Preserve labels from earlier versions so saved drawing scripts still run.
_LEGACY_NAMES = ("开放式论文图", "分层架构图", "分区流程图", "黑白线稿")


def style_for(choice=None):
    """Resolve an ordinal, key or menu label. Interpret free-form requests in chat."""
    if isinstance(choice, Style):
        return choice
    value = "" if choice is None else " ".join(str(choice).casefold().split())
    if value in ("", "默认", "默认风格", "default"):
        value = DEFAULT
    value = re.sub(r"^(?:风格|style)\s*", "", value)
    for index, style in enumerate(STYLES):
        name = style.name.casefold()
        legacy = _LEGACY_NAMES[index]
        if value in (style.number, str(index + 1), "一二三四"[index], style.key,
                     name, f"{style.number} {name}", option_label(style).casefold(),
                     legacy, f"{style.number} {legacy}",
                     f"{style.number} {legacy}（默认）"):
            return style
    raise ValueError(f"Unknown style {choice!r}. Choose " +
                     ", ".join(s.number + " " + s.name for s in STYLES))


@lru_cache(None)
def latin(serif):
    if not serif:
        return "Liberation Sans"
    match = subprocess.check_output(["fc-match", "-f", "%{family}", "Times New Roman"], text=True)
    return "Times New Roman" if "Times New Roman" in match.split(",") else "Liberation Serif"


def family_for(s, style):
    if re.search(r"[\u2e80-\u9fff\uf900-\ufaff\uff01-\uffef\U00020000-\U000323af]", s):
        return "Noto Serif CJK SC" if style.serif else "Noto Sans CJK SC"
    return latin(style.serif)


class Figure(BaseFigure):
    """Use the preset for typography and drawing primitives. The author still controls composition."""
    def __init__(self, title, h=1100, w=1800, desc="", mm=180, *, style=None):
        super().__init__(title, h, w, desc, mm)
        self.style = style_for(style)
        self.raw(f'<metadata data-figure-style="{self.style.key}">{self.style.name}</metadata>')

    def t(self, x, y, s, sz=27, c=None, bold=False, anchor="middle", mw=None, key=None,
          *, italic=False, family=None):
        s = str(s)
        if not s:
            return
        face = family or family_for(s, self.style)
        # Do not synthesize a slanted Chinese face when the installed family lacks one.
        italic = italic and "CJK" not in face
        measured = face + (":slant=italic" if italic else "")
        ww = width(s, sz, bold, measured)
        if mw and ww > mw:
            sz *= mw / ww
            ww = mw
            if sz * self.mm * 72 / self.w / 25.4 < 6.8:
                self.issues.append("Small label after fitting: " + s)
        dx = {"start": 0, "middle": .5, "end": 1}[anchor] * ww
        self.loc(x - dx, y - sz * .49, ww, sz * .98, s)
        fallback = "serif" if self.style.serif else "sans-serif"
        families = face + (", Liberation Serif" if face == "Times New Roman" else "") + ", " + fallback
        attr = ' font-style="italic"' if italic else ""
        dy = .36 if "CJK" in face else .325 if self.style.serif else .34
        self.raw(f'<text id={quoteattr(key or self.key("label"))} data-role="label" '
                 f'x="{fmt(x)}" y="{fmt(y + dy * sz)}" font-family={quoteattr(families)} '
                 f'font-size="{fmt(sz)}" font-weight="{700 if bold else 400}"{attr} '
                 f'fill="{c or self.style.ink}" text-anchor="{anchor}" xml:space="preserve">'
                 f'{escape(s)}</text>')

    def head(self, x, y, s, sz=31, c=None, a="middle", mw=None):
        self.t(x, y, s, sz, c, True, a, mw)

    def note(self, x, y, s, sz=26, c=None, a="middle", mw=None):
        self.t(x, y, s, sz, c or self.style.muted, False, a, mw, italic=self.style.serif)

    def lines(self, x, y, ls, sz=26, c=None, gap=36, a="middle", mw=None, bold=False):
        super().lines(x, y, ls, sz, c or self.style.muted, gap, a, mw, bold)

    def dot(self, x, y, r, c=None, stroke="none", sw=2):
        super().dot(x, y, r, c or self.style.ink, stroke, sw)

    def ell(self, x, y, rx, ry, c=None, stroke="none", sw=2):
        super().ell(x, y, rx, ry, c or self.style.ink, stroke, sw)

    def poly(self, pp, c=None, stroke="none", sw=2):
        super().poly(pp, c or self.style.ink, stroke, sw)

    def path(self, d, c="none", stroke=None, sw=2, dash=""):
        super().path(d, c, stroke or self.style.ink, sw, dash)

    def line(self, pp, c=None, sw=None, dash=""):
        super().line(pp, c or self.style.ink, sw or self.style.stroke, dash)

    def slab(self, x, y, w, h, d, c=None, cols=5, rows=6, seed=5):
        super().slab(x, y, w, h, d, c or self.style.muted, cols, rows, seed)

    def section(self, y, letter, title, note="", x=42, x2=None):
        x2 = x2 or self.w - 42
        with self.group(title, "panel"):
            if y > 100:
                self.line([(x, y-45), (x2, y-45)], tint(self.style.muted,.43), 1.75)
            self.head(x, y, "(" + letter + ")", 32, self.style.first, "start")
            self.head(x+65, y, title, 32, self.style.ink, "start")
            if note:
                self.note(x2, y, note, 25, self.style.muted, "end")

    def arr(self, pp, c=None, sw=None, dash="", name="", ah=None, key=None):
        super().arr(pp, c or self.style.muted, sw or self.style.stroke, dash,
                    name, ah or self.style.tip, key)

    def eq(self, x, y, tex, sz=32, c=None, mw=None):
        super().eq(x, y, tex, sz, c or self.style.ink, mw)

    def mod(self, x, y, w, h, title, sub="", c=None, fill=None, sz=28, ss=25, key=None):
        """Label an operation. Group by spacing in paper/mono, unless a fill is requested."""
        color = c or self.style.ink
        with self.group(title, "node", key):
            if fill is not None or self.style.key in ("layers", "panels"):
                panels = self.style.key == "panels"
                self.box(x, y, w, h, fill or (tint(color, .065) if panels else W),
                         color, 1.9, 9 if panels else 0)
                self.boxes.append((x, y, x+w, y+h, title))
            ls = sub.splitlines()
            top = y + h / 2 - (1.33 * ss * len(ls) + (4 if ls else 0)) / 2
            self.head(x+w/2, top, title, sz, color, mw=w-12)
            for i, label in enumerate(ls):
                self.note(x+w/2, top + (sz+ss)/2 + 8 + 1.33*ss*i, label, ss, mw=w-12)

    def brace(self, x, y0, y1, reach=19, c=None, sw=2.2):
        """Right brace for a collection. A negative reach opens it to the right."""
        if y1 <= y0:
            raise ValueError("Brace needs positive height.")
        m = (y0+y1)/2
        d = min((y1-y0)/5, abs(reach)*1.25)
        u = reach/2
        self.path(f"M{x} {y0} q{u} 0 {u} {d} V{m-d} q0 {d} {u} {d} "
                  f"q{-u} 0 {-u} {d} V{y1-d} q0 {d} {-u} {d}",
                  "none", c or self.style.muted, sw)

    def planes(self, x, y, w, h, c=None, *, count=3, cols=6, rows=8, name="Feature planes", key=None):
        """Packed feature sheets inside a bounding rectangle. Grids are symbolic, not measurements."""
        if min(w, h, count, rows, cols) <= 0:
            raise ValueError("Positive dimensions, sheet and grid counts required.")
        ink = c or self.style.muted
        stroke = tint(ink, .68)
        mono = self.style.key == "mono"
        spread = .32*w if count > 1 else 0
        thickness = min(.065*w, .055*h)
        face = w - spread - thickness
        slope = min(face*.285, h*.22)
        depth = min(spread*.25, h*.12)
        height = h - slope - depth - .42*thickness
        with self.group(name, "node", key):
            for k in reversed(range(count)):
                t = k / max(count-1, 1)
                x0, y0 = x+spread*t, y+depth*(1-t)+.42*thickness
                def p(u, v, back=0):
                    return (x0+face*u+back*thickness, y0+slope*u+height*v-back*.42*thickness)
                with self.group(f"{name} {k+1}", "sheet"):
                    self.poly([p(0,0), p(1,0), p(1,0,1), p(0,0,1)],
                              W if mono else tint(ink,.10+.12*t), stroke, .9)
                    self.poly([p(1,0), p(1,0,1), p(1,1,1), p(1,1)],
                              W if mono else tint(ink,.71+.20*t), stroke, .9)
                    self.poly([p(0,0), p(1,0), p(1,1), p(0,1)],
                              W if mono else tint(ink,.28+.23*t), stroke, .95)
                    grid = tint(ink,.50) if mono else W
                    for j in range(1, rows):
                        self.line([p(0,j/rows), p(1,j/rows)], grid, .95)
                    for i in range(1, cols):
                        self.line([p(i/cols,0), p(i/cols,1)], grid, .95)


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description="List figure styles, prepare a question for the host, or resolve a submitted choice.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--query", action="store_true", help="Print the JSON question for the host to present.")
    mode.add_argument("--resolve", metavar="ANSWER", help="Print the style key for a submitted answer.")
    args = parser.parse_args()
    if args.query:
        print(json.dumps(style_query(), ensure_ascii=False, indent=2))
    elif args.resolve is not None:
        if not args.resolve.strip():
            parser.error("No answer received. A preselected option is not a submitted choice.")
        try:
            print(style_for(args.resolve).key)
        except ValueError as e:
            parser.error(str(e))
    else:
        for item in STYLES:
            print(item.number, item.key, item.name, " (default)" if item.key == DEFAULT else "")
