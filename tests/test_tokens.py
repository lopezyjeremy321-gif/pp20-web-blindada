"""Contraste de las 3 marcas en claro y oscuro, y sin hex crudo fuera de la capa 1."""
import re
import unittest
from pathlib import Path

CSS = (Path(__file__).resolve().parent.parent / "web" / "site.css").read_text(encoding="utf-8")
END = CSS.index("Capa 2")
PRIMS = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", CSS[:END]))


def vars_of(block):
    return dict(re.findall(r"--([\w-]+):\s*var\(--([\w-]+)\)", block))


def grab(rx):
    return vars_of(re.search(rx + r"\s*\{([^}]*)\}", CSS).group(1))


LIGHT = grab(r"Capa 2[^\n]*\n:root")
DARK = grab(r':root\[data-theme="dark"\]')
BRAND_L = {b: grab(rf'\nbody\[data-brand="{b}"\]') for b in ("ceiba", "yaque")}
BRAND_D = {b: grab(rf':root\[data-theme="dark"\] body\[data-brand="{b}"\]') for b in ("ceiba", "yaque")}


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


TEXT = [("fg", "bg"), ("fg", "surface"), ("fg", "surface-2"), ("fg-muted", "bg"), ("fg-muted", "surface"), ("brand", "bg"), ("brand", "surface"),
        ("band-fg", "band-bg"), ("band-accent", "band-bg"), ("action-fg", "action-bg"), ("ok", "ok-bg"), ("error", "error-bg"), ("error", "surface"), ("fg", "brand-bg")]
UI = [("border-strong", "surface"), ("focus", "bg"), ("focus", "surface"), ("action-bg", "surface"), ("action-bg", "bg")]


class Tokens(unittest.TestCase):
    def test_contraste_por_marca_y_tema(self):
        for brand in ("jl", "ceiba", "yaque"):
            for name in ("claro", "oscuro"):
                # Cascada real: html (claro u oscuro) < body[data-brand] < html[oscuro] body[data-brand]
                th = dict(LIGHT if name == "claro" else DARK)
                if brand != "jl":
                    th.update(BRAND_L[brand])
                    if name == "oscuro":
                        th.update(BRAND_D[brand])
                for a, b in TEXT:
                    self.assertGreaterEqual(ratio(PRIMS[th[a]], PRIMS[th[b]]), 4.5, f"{brand} {name}: {a}/{b} = {ratio(PRIMS[th[a]], PRIMS[th[b]]):.2f}")
                for a, b in UI:
                    self.assertGreaterEqual(ratio(PRIMS[th[a]], PRIMS[th[b]]), 3.0, f"{brand} {name}: {a}/{b}")

    def test_sin_hex(self):
        self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b", CSS[END:]), [])


if __name__ == "__main__":
    unittest.main()
