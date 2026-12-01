"""Verificación medida de P20 (sitio servido en local, puerto 4340):
- axe-core en todas las páginas, claro y oscuro
- consentimiento: peticiones reales a /pixel/*.gif en 4 escenarios (sin decidir, aceptar, rechazar, GPC + aceptar)
- JSON-LD válido y completo en los sitios demo
- reglas de publicidad de abogados en los textos del despacho
- validación accesible del formulario (resumen de errores con foco)
Salida: verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PORT = 4340
PAGES = ["/", "/es/", "/privacy/", "/es/privacidad/", "/accessibility/", "/es/accesibilidad/",
         "/demo/ceiba/", "/demo/ceiba/es/", "/demo/yaque/", "/demo/yaque/es/"]
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
GPC_JS = "Object.defineProperty(Navigator.prototype, 'globalPrivacyControl', { get: () => true, configurable: true });"
# Lo que una web de abogados no debe decir (reglas de publicidad) y lo que debe incluir
BANNED = [r"\bguarantee", r"garantiz", r"we will win", r"ganaremos", r"\bexperts?\b", r"especialistas?\b", r"the best\b", r"los mejores\b", r"\bnotario\b(?! s)"]
REQUIRED = {"en": ["Attorney advertising", "Responsible attorney", "Prior results do not guarantee", "does not create an attorney-client relationship", "Not certified by the Texas Board of Legal Specialization"],
            "es": ["Publicidad de abogados", "Abogada responsable", "no garantizan un resultado similar", "no crea una relación abogado-cliente", "No certificada por el Texas Board of Legal Specialization"]}


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def consent_runs(b, base):
    out = {}
    scenarios = {"no_choice": (False, None), "accept": (False, "#c-accept"), "reject": (False, "#c-reject"), "gpc_accept": (True, "#c-accept")}
    for name, (gpc, click) in scenarios.items():
        ctx = b.new_context()
        if gpc:
            ctx.add_init_script(GPC_JS)
        page = ctx.new_page()
        hits = []
        page.on("request", lambda r: hits.append(r.url.split("/pixel/")[1].split(".gif")[0]) if "/pixel/" in r.url else None)
        page.goto(base + "/demo/ceiba/", wait_until="networkidle")
        default = page.evaluate("() => JSON.stringify(window.dataLayer[0])")
        gpc_note = page.is_visible("#consent-gpc")  # antes de decidir, con el banner abierto
        if click:
            page.click(click)
            page.wait_for_timeout(400)
        out[name] = {"pixels": sorted(set(hits)), "default_all_denied": all(x in default for x in ('"ad_storage":"denied"', '"analytics_storage":"denied"', '"ad_user_data":"denied"', '"ad_personalization":"denied"')),
                     "gpc_notice_visible": gpc_note if gpc else None, "signals": page.evaluate("() => window.__consent && window.__consent.signals")}
        ctx.close()
    expected = {"no_choice": [], "accept": ["ads", "analytics"], "reject": [], "gpc_accept": ["analytics"]}
    passed = sum(out[k]["pixels"] == v and out[k]["default_all_denied"] for k, v in expected.items())
    return out, passed, len(expected)


def main():
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Q, directory=str(SITE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PORT}"
    axe_res, jsonld, form = {}, {}, {}
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            for path in PAGES:
                for scheme in ("light", "dark"):
                    ctx = b.new_context(color_scheme=scheme)
                    ctx.add_init_script("try { localStorage.setItem('consent-v1', JSON.stringify({analytics:false, ads:false})); } catch (e) {}")
                    p = ctx.new_page()
                    p.goto(base + path, wait_until="networkidle")
                    v = Axe().run(p, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                    axe_res[f"{path} {scheme}"] = [(x["id"], len(x["nodes"])) for x in v]
                    ctx.close()
            # banner visible también debe ser accesible
            ctx = b.new_context()
            p = ctx.new_page()
            p.goto(base + "/demo/ceiba/es/", wait_until="networkidle")
            p.click("#c-choose")
            v = Axe().run(p, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
            axe_res["/demo/ceiba/es/ banner abierto"] = [(x["id"], len(x["nodes"])) for x in v]
            # formulario: enviar vacío -> resumen de errores con foco y campos marcados
            p.click("#c-reject")
            p.click("#intake button[type=submit]")
            p.wait_for_timeout(200)
            form = {"summary_visible": p.is_visible("#form-errors"), "focus_on_summary": p.evaluate("() => document.activeElement.id") == "form-errors",
                    "invalid_fields": p.evaluate("() => document.querySelectorAll('[aria-invalid=true]').length")}
            ctx.close()
            # WCAG 2.4.11: con el banner abierto, ningún elemento enfocado queda tapado por él
            ctx = b.new_context(viewport={"width": 1280, "height": 800})
            p = ctx.new_page()
            p.goto(base + "/demo/ceiba/", wait_until="networkidle")
            hidden_focus = 0
            for _ in range(30):
                p.keyboard.press("Tab")
                hidden_focus += p.evaluate("""() => { const el = document.activeElement, b = document.getElementById('consent');
                    if (!el || el === document.body || !b || b.hidden || b.contains(el)) return 0;
                    const r = el.getBoundingClientRect(), k = b.getBoundingClientRect();
                    return (r.bottom > k.top && r.top < k.bottom && r.right > k.left && r.left < k.right) ? 1 : 0; }""")
            form["focus_obscured_by_banner"] = hidden_focus
            ctx.close()
            consent, c_pass, c_total = consent_runs(b, base)
            for path in ("/demo/ceiba/", "/demo/yaque/"):
                p = b.new_page()
                p.goto(base + path, wait_until="networkidle")
                data = json.loads(p.inner_text('script[type="application/ld+json"]'))
                need = ["@context", "@type", "name", "url", "telephone", "address", "areaServed", "availableLanguage"]
                jsonld[path] = {"type": data.get("@type"), "missing": [k for k in need if k not in data], "demo_in_name": "(demo)" in data.get("name", "")}
                p.close()
            b.close()
    finally:
        srv.shutdown()

    ads = {}
    for lang, rel in (("en", "demo/ceiba/index.html"), ("es", "demo/ceiba/es/index.html")):
        text = re.sub(r"<[^>]+>", " ", (SITE / rel).read_text(encoding="utf-8"))
        text = re.sub(r"\s+", " ", text)
        body_no_disclaimer = text.replace("Prior results do not guarantee", "").replace("no garantizan un resultado similar", "").replace("We are not notarios", "").replace("No somos notarios", "")
        ads[lang] = {"banned_found": [w for w in BANNED if re.search(w, body_no_disclaimer, re.I)], "required_missing": [r for r in REQUIRED[lang] if r not in text]}
    node = subprocess.run(["node", "--test", str(ROOT / "tests" / "intake.test.mjs")], capture_output=True, text=True, encoding="utf-8")
    m = re.search(r"pass (\d+)", node.stdout)
    t = re.search(r"tests (\d+)", node.stdout)
    total_viol = sum(n for v in axe_res.values() for _, n in v)
    ads_ok = sum(1 for v in ads.values() for _ in REQUIRED["en"]) - sum(len(v["required_missing"]) + len(v["banned_found"]) for v in ads.values())
    res = {"axe": {"pages_x_themes": len(axe_res), "violations": total_viol, "detail": {k: v for k, v in axe_res.items() if v}},
           "consent": {"scenarios": consent, "passed": c_pass, "total": c_total},
           "form_client_validation": form, "jsonld": jsonld,
           "attorney_ads": ads, "intake_api_tests": {"passed": int(m.group(1)) if m else 0, "total": int(t.group(1)) if t else 0},
           "summary": {"axe": total_viol, "consent": f"{c_pass}/{c_total}", "intake": f"{int(m.group(1)) if m else 0}/{int(t.group(1)) if t else 0}",
                       "ads_rules": f"{ads_ok}/{2 * len(REQUIRED['en'])}"}}
    (ROOT / "verificacion").mkdir(exist_ok=True)
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("summary", "form_client_validation", "jsonld", "attorney_ads")}, ensure_ascii=False, indent=1))
    print("consent:", {k: v["pixels"] for k, v in consent.items()}, "gpc aviso:", consent["gpc_accept"]["gpc_notice_visible"])
    if res["axe"]["detail"]:
        print("axe:", res["axe"]["detail"])


if __name__ == "__main__":
    main()
