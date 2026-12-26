"""Paleta, fontes e peças comuns aos SVGs do perfil.

As cores são as do portfólio (lucas-levingston.vercel.app): preto, azul escuro
e azul claro.
"""

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
W = 880

BLACK = "#050608"
CARD = "#0B0E14"
CHIP = "#121824"
LINE = "#DCE8F5"  # sempre com opacidade baixa
TEXT = "#E6EEF7"
SOFT = "#93A1B3"
FAINT = "#6B788A"
DEEP = "#1E40AF"
ROYAL = "#2F5FE8"
SKY = "#4DB5FF"

# O GitHub exibe SVG como <img>: só fontes do sistema funcionam.
SANS = "'Segoe UI', Inter, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, Menlo, monospace"

GRADIENT = (
    '<linearGradient id="g" x1="0" x2="1">'
    f'<stop offset="0" stop-color="{ROYAL}"/><stop offset="1" stop-color="{SKY}"/>'
    "</linearGradient>"
)


def esc(value: object) -> str:
    return escape(str(value), quote=True)


def text(x, y, content, size, fill=TEXT, weight=400, anchor="start", mono=False, extra=""):
    cls = ' class="m"' if mono else ""
    return (
        f'<text{cls} x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" '
        f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{esc(content)}</text>'
    )


def prompt(x, y, content):
    """Linha de terminal: "$ comando"."""
    return (
        f'<text class="m" x="{x}" y="{y}" font-size="13" fill="{FAINT}">'
        f'<tspan fill="{SKY}">$</tspan> {esc(content)}</text>'
    )


def rule(x, y, w, h, opacity=0.12):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{LINE}" fill-opacity="{opacity}"/>'


def frame(w, h, radius=14):
    return (
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{radius}" '
        f'fill="{CARD}" stroke="{LINE}" stroke-opacity=".14"/>'
    )


def measure(content: str, size: float, mono=False) -> float:
    """Largura aproximada, com folga para fontes mais largas."""
    if mono:
        return len(content) * size * 0.61
    units = sum(0.3 if c in "il.,:;'|!I ()tfrj" else 0.86 if c in "MWmw@%" else 0.575 for c in content)
    return units * size


def wrap(content: str, size: float, limit: float) -> list[str]:
    lines = [""]
    for word in content.split():
        candidate = f"{lines[-1]} {word}".strip()
        if lines[-1] and measure(candidate, size) > limit:
            lines.append(word)
        else:
            lines[-1] = candidate
    return lines


def paragraph(x, y, content, size, limit, leading, fill=TEXT, max_lines=None):
    lines = wrap(content, size, limit)
    if max_lines and len(lines) > max_lines:
        raise ValueError(f"Texto longo demais ({len(lines)} linhas): {content}")
    return "".join(text(x, y + i * leading, line, size, fill) for i, line in enumerate(lines)), len(lines)


def save(name: str, w: int, h: int, label: str, body: str, css: str = "") -> None:
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-labelledby="t"><title id="t">{esc(label)}</title>'
        f"<style>text{{font-family:{SANS}}}.m{{font-family:{MONO}}}{css}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
        f"<defs>{GRADIENT}</defs>\n{body}\n</svg>\n",
        encoding="utf-8",
    )
    print("  " + name)
