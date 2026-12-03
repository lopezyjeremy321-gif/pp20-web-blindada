"""Genera el sitio: caso de servicio (/, /es/), despacho demo (/demo/ceiba/, /demo/ceiba/es/),
techos demo (/demo/yaque/, /demo/yaque/es/), privacidad y accesibilidad (EN/ES). Copia la función /api/intake.
Uso: python scripts/build_site.py"""
import base64
import json
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BASE = "https://pp20-web-blindada.vercel.app"
CAL = "https://cal.com/viralclip-studio/15min"
RES = ROOT / "verificacion" / "resultados.json"
R = json.loads(RES.read_text(encoding="utf-8")) if RES.exists() else {}
GIF = base64.b64decode("R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7")


def page(lang, brand, path, alt, title, desc, body, *, noindex=False, consent=False, form=False, jsonld=None, nav=None, home=None, mark="JL", name="Web blindada"):
    other = "es" if lang == "en" else "en"
    scripts = '<script src="/theme.js" defer></script>' + ('<script src="/consent.js" defer></script>' if consent else "") + ('<script src="/form.js" defer></script>' if form else "")
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    navs = "".join(f'<a href="{h}"{" class=\"call\"" if c else ""}>{escape(t)}</a>' for t, h, c in (nav or []))
    demo = (f'<aside class="demo-note" aria-label="{"Aviso de demostración" if lang == "es" else "Demo notice"}">' + ("Sitio de demostración: empresa ficticia, no es un despacho real. " if lang == "es" else "Demo site: fictional business, not a real law office or contractor. ")
            + f'<a href="{"/es/" if lang == "es" else "/"}">{"Ver el servicio" if lang == "es" else "See the service"}</a></aside>') if noindex else ""
    priv = "/es/privacidad/" if lang == "es" else "/privacy/"
    acc = "/es/accesibilidad/" if lang == "es" else "/accessibility/"
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{BASE}{path}"><link rel="alternate" hreflang="{other}" href="{BASE}{alt}"><link rel="alternate" hreflang="{lang}" href="{BASE}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">{scripts}{ld}</head>
<body data-brand="{brand}"><a class="skip" href="#main">{"Saltar al contenido" if lang == "es" else "Skip to content"}</a>{demo}
<div class="wrap"><header class="top"><a class="brand" href="{home or path}"><span class="mark" aria-hidden="true">{mark}</span>{escape(name)}</a>
<nav aria-label="{"Principal" if lang == "es" else "Main"}">{navs}<a href="{alt}" lang="{other}">{"English" if lang == "es" else "Español"}</a><button class="theme-btn" id="theme" type="button">{"Oscuro / claro" if lang == "es" else "Dark / light"}</button></nav></header></div>
<main id="main">{body}</main>
<footer><div class="wrap">{{FOOT}}<ul class="foot-links"><li><a href="{priv}">{"Privacidad" if lang == "es" else "Privacy"}</a></li><li><a href="{acc}">{"Accesibilidad" if lang == "es" else "Accessibility"}</a></li>
{'<li><button type="button" data-open-consent>' + ("Preferencias de privacidad" if lang == "es" else "Privacy choices") + '</button></li>' if consent else ''}</ul></div></footer></body></html>"""


# ───────── Despacho de inmigración (demo) ─────────
CEIBA = {
    "en": {"title": "Ceiba Immigration Law (demo) · Houston immigration attorney", "desc": "Demo site of a fictional bilingual immigration law office in Houston.",
           "kicker": "Immigration law · Houston, Texas", "h1": "Immigration help in <em>your language</em>, from a licensed attorney.",
           "lede": "Asylum, family petitions, DACA renewals, work visas and removal defense. Consultations in English and Spanish, in person or by video.",
           "facts": ["Responsible attorney: Lucía Ceballos (fictional), licensed in Texas", "Office hours Monday–Friday, 9 am–6 pm", "We answer every inquiry within one business day"],
           "cta": "Request a consultation", "call": "Call (713) 555-0142", "areas": "Practice areas",
           "items": [("Asylum", "Preparing applications and hearings, step by step."), ("Family petitions", "Bringing spouses, children and parents through the legal process."),
                     ("DACA renewals", "Timely renewals and document review."), ("Work visas", "Options for employers and workers."), ("Removal defense", "Representation before immigration court.")],
           "how": "How a consultation works", "steps": "You send a short message → a person reviews it → we schedule a consultation → you receive a written plan of next steps and fees.",
           "form_h": "Request a consultation", "office": "Office", "addr": "1200 Example Street, Suite 300, Houston, TX 77002 (fictional address)",
           "foot": "Attorney advertising. Responsible attorney: Lucía Ceballos (fictional), licensed in Texas. Prior results do not guarantee a similar outcome. Contacting us does not create an attorney-client relationship. Not certified by the Texas Board of Legal Specialization. We are not notarios: only licensed attorneys can give legal advice."},
    "es": {"title": "Ceiba Immigration Law (demo) · abogada de inmigración en Houston", "desc": "Sitio demo de un despacho ficticio de inmigración bilingüe en Houston.",
           "kicker": "Derecho migratorio · Houston, Texas", "h1": "Ayuda migratoria en <em>su idioma</em>, con una abogada con licencia.",
           "lede": "Asilo, peticiones familiares, renovaciones de DACA, visas de trabajo y defensa contra deportación. Consultas en español e inglés, en persona o por video.",
           "facts": ["Abogada responsable: Lucía Ceballos (ficticia), con licencia en Texas", "Horario de lunes a viernes, de 9 a 18 h", "Respondemos cada consulta en un día hábil"],
           "cta": "Pedir una consulta", "call": "Llamar al (713) 555-0142", "areas": "Áreas de práctica",
           "items": [("Asilo", "Preparación de la solicitud y de las audiencias, paso a paso."), ("Peticiones familiares", "Trámites para cónyuges, hijos y padres por la vía legal."),
                     ("Renovación de DACA", "Renovaciones a tiempo y revisión de documentos."), ("Visas de trabajo", "Opciones para empleadores y trabajadores."), ("Defensa contra deportación", "Representación ante la corte de inmigración.")],
           "how": "Cómo funciona la consulta", "steps": "Usted envía un mensaje corto → una persona lo revisa → coordinamos la consulta → recibe por escrito los próximos pasos y los honorarios.",
           "form_h": "Pedir una consulta", "office": "Oficina", "addr": "1200 Example Street, Suite 300, Houston, TX 77002 (dirección ficticia)",
           "foot": "Publicidad de abogados. Abogada responsable: Lucía Ceballos (ficticia), con licencia en Texas. Los resultados anteriores no garantizan un resultado similar. Contactarnos no crea una relación abogado-cliente. No certificada por el Texas Board of Legal Specialization. No somos notarios: solo un abogado con licencia puede dar asesoría legal."},
}
YAQUE = {
    "en": {"title": "Techos Yaque Roofing (demo) · Orlando roofer", "desc": "Demo site of a fictional bilingual roofing contractor in Orlando.",
           "kicker": "Roofing · Orlando, Florida", "h1": "Roofs that hold through hurricane season.",
           "lede": "Repairs, replacements and storm inspections. Written estimates, photos of every job and service in Spanish or English.",
           "facts": ["Florida license CCC-DEMO-000 (fictional)", "Free visit and written estimate", "Help documenting insurance claims"],
           "cta": "Get a free estimate", "call": "Call (407) 555-0187", "areas": "Services",
           "items": [("Roof repair", "Leaks, missing shingles and flashing."), ("Roof replacement", "Shingle, metal and tile roofs."), ("Storm inspection", "Photo report after a storm."), ("Insurance claims", "Documentation for your adjuster.")],
           "how": "How it works", "steps": "You send a request → we call within one business day → free visit → written estimate with photos.",
           "form_h": "Get a free estimate", "office": "Service area", "addr": "Orange, Seminole and Osceola counties (fictional business)",
           "foot": "Fictional contractor for demonstration. Estimates are written and free; final prices depend on inspection."},
    "es": {"title": "Techos Yaque Roofing (demo) · techos en Orlando", "desc": "Sitio demo de un contratista ficticio de techos bilingüe en Orlando.",
           "kicker": "Techos · Orlando, Florida", "h1": "Techos que aguantan la temporada de huracanes.",
           "lede": "Reparaciones, cambios de techo e inspecciones por tormenta. Presupuesto por escrito, fotos de cada trabajo y atención en español o inglés.",
           "facts": ["Licencia de Florida CCC-DEMO-000 (ficticia)", "Visita y presupuesto escrito sin costo", "Ayuda para documentar reclamos al seguro"],
           "cta": "Pedir presupuesto gratis", "call": "Llamar al (407) 555-0187", "areas": "Servicios",
           "items": [("Reparación de techo", "Goteras, tejas sueltas y tapajuntas."), ("Cambio de techo", "Tejas asfálticas, metal y teja."), ("Inspección por tormenta", "Informe con fotos después de una tormenta."), ("Reclamos al seguro", "Documentación para su ajustador.")],
           "how": "Cómo funciona", "steps": "Usted envía la solicitud → le llamamos en un día hábil → visita sin costo → presupuesto escrito con fotos.",
           "form_h": "Pedir presupuesto gratis", "office": "Zona de servicio", "addr": "Condados de Orange, Seminole y Osceola (empresa ficticia)",
           "foot": "Contratista ficticio para demostración. Los presupuestos son escritos y sin costo; el precio final depende de la inspección."},
}
MATTER_OPTS = {
    "ceiba": {"en": [("asylum", "Asylum"), ("family", "Family petition"), ("daca", "DACA renewal"), ("work", "Work visa"), ("removal", "Removal defense"), ("other", "Other")],
              "es": [("asylum", "Asilo"), ("family", "Petición familiar"), ("daca", "Renovación de DACA"), ("work", "Visa de trabajo"), ("removal", "Defensa contra deportación"), ("other", "Otro")]},
    "yaque": {"en": [("repair", "Roof repair"), ("replace", "Roof replacement"), ("inspection", "Storm inspection"), ("insurance", "Insurance claim"), ("other", "Other")],
              "es": [("repair", "Reparación"), ("replace", "Cambio de techo"), ("inspection", "Inspección por tormenta"), ("insurance", "Reclamo al seguro"), ("other", "Otro")]},
}


def intake_form(brand, lang):
    es = lang == "es"
    opts = "".join(f'<option value="{v}">{escape(t)}</option>' for v, t in MATTER_OPTS[brand][lang])
    lbl = (lambda e, s: s if es else e)
    warn = ("Demo: no escriba datos personales reales. " if es else "Demo: do not enter real personal information. ") + (
        ("No envíe información confidencial. Contactarnos no crea una relación abogado-cliente." if es else "Do not send confidential information. Contacting us does not create an attorney-client relationship.") if brand == "ceiba" else "")
    return f"""<div class="err-summary" id="form-errors" tabindex="-1" hidden role="alert"><h3>{lbl("Please fix the following", "Revise lo siguiente")}</h3><ul id="form-errors-list"></ul></div>
<form id="intake" data-brand="{brand}" novalidate>
<p class="notice">{escape(warn)}</p>
<div class="row"><label for="name">{lbl("Full name", "Nombre completo")}</label><input type="text" id="name" name="name" autocomplete="name" aria-describedby="name-err" required><p class="err" id="name-err"></p></div>
<div class="row"><label for="email">{lbl("Email", "Correo electrónico")}</label><input type="email" id="email" name="email" autocomplete="email" aria-describedby="email-err" required><p class="err" id="email-err"></p></div>
<div class="row"><label for="phone">{lbl("Phone (optional)", "Teléfono (opcional)")}</label><input type="tel" id="phone" name="phone" autocomplete="tel" aria-describedby="phone-err"><p class="err" id="phone-err"></p></div>
<div class="row"><label for="matter">{lbl("Topic", "Tema")}</label><select id="matter" name="matter" aria-describedby="matter-err" required><option value="">{lbl("Choose one", "Elija uno")}</option>{opts}</select><p class="err" id="matter-err"></p></div>
<div class="row"><label for="message">{lbl("Tell us briefly about your situation", "Cuéntenos brevemente su situación")}</label><textarea id="message" name="message" aria-describedby="message-hint message-err" maxlength="1500" required></textarea><p class="hint" id="message-hint">{lbl("Up to 1,500 characters.", "Hasta 1.500 caracteres.")}</p><p class="err" id="message-err"></p></div>
<div class="hp" aria-hidden="true"><label for="website">Website</label><input type="text" id="website" name="website" tabindex="-1" autocomplete="off"></div>
<div class="row check"><input type="checkbox" id="consent-contact" aria-describedby="consent-contact-err" required><label for="consent-contact">{lbl("I agree to be contacted about my inquiry.", "Acepto que me contacten sobre mi consulta.")}</label></div><p class="err" id="consent-contact-err"></p>
<button class="btn" type="submit">{lbl("Send", "Enviar")}</button></form>
<div class="result" id="form-done" tabindex="-1" hidden><p id="done-msg"></p>
<div id="firm-view" hidden><h3>{lbl("What the office sees (demo view)", "Lo que ve la oficina (vista demo)")}</h3><p id="firm-summary"></p>
<p>{lbl("Draft reply waiting for human approval — nothing has been sent:", "Borrador de respuesta esperando aprobación humana — no se ha enviado nada:")}</p><pre id="firm-draft"></pre></div></div>"""


def demo_site(brand, data, lang, mark, name):
    t = data[lang]
    es = lang == "es"
    base = f"/demo/{brand}/"
    path = base + ("es/" if es else "")
    alt = base + ("" if es else "es/")
    tel = t["call"].split()[-2] + t["call"].split()[-1] if brand else ""
    facts = "".join(f"<li>{escape(f)}</li>" for f in t["facts"])
    items = "".join(f'<li class="card"><h3>{escape(a)}</h3><p>{escape(b)}</p></li>' for a, b in t["items"])
    body = (f'<div class="band"><div class="wrap hero"><div><p class="kicker">{escape(t["kicker"])}</p><h1>{t["h1"]}</h1><p>{escape(t["lede"])}</p>'
            f'<div class="actions"><a class="btn" href="#consulta">{escape(t["cta"])}</a><a class="btn ghost" href="tel:+1{tel.replace("(", "").replace(")", "").replace("-", "")}">{escape(t["call"])}</a></div></div>'
            f'<ul class="facts">{facts}</ul></div></div>'
            f'<div class="wrap"><section aria-labelledby="areas"><h2 id="areas">{escape(t["areas"])}</h2><ul class="cards">{items}</ul></section>'
            f'<section aria-labelledby="how"><h2 id="how">{escape(t["how"])}</h2><p>{escape(t["steps"])}</p></section>'
            f'<section aria-labelledby="consulta-h" id="consulta"><div class="split"><div><h2 id="consulta-h">{escape(t["form_h"])}</h2>{intake_form(brand, lang)}</div>'
            f'<div><h2>{escape(t["office"])}</h2><p>{escape(t["addr"])}</p><p>{escape(t["call"])}</p></div></div></section></div>')
    typ = "LegalService" if brand == "ceiba" else "RoofingContractor"
    jsonld = {"@context": "https://schema.org", "@type": typ, "name": name, "url": BASE + path, "telephone": "+1-713-555-0142" if brand == "ceiba" else "+1-407-555-0187",
              "availableLanguage": ["en", "es"], "areaServed": "Houston, TX" if brand == "ceiba" else "Orlando, FL",
              "address": {"@type": "PostalAddress", "streetAddress": "1200 Example Street, Suite 300" if brand == "ceiba" else "Service area only",
                          "addressLocality": "Houston" if brand == "ceiba" else "Orlando", "addressRegion": "TX" if brand == "ceiba" else "FL", "addressCountry": "US"},
              "description": t["desc"]}
    nav = [(t["areas"], path + "#areas", False), (t["cta"], path + "#consulta", True)]
    html = page(lang, brand, path, alt, t["title"], t["desc"], body, noindex=True, consent=True, form=True, jsonld=jsonld, nav=nav, home=path, mark=mark, name=name)
    return html.replace("{FOOT}", f'<p class="legal">{escape(t["foot"])}</p>')


# ───────── Caso de servicio (Jeremy) ─────────
def case(lang):
    es = lang == "es"
    m = R.get("summary", {})
    metrics = [(m.get("axe", "—"), "violaciones de accesibilidad (axe)" if es else "accessibility violations (axe)"),
               (m.get("consent", "—"), "pruebas de consentimiento y GPC" if es else "consent and GPC tests"),
               (m.get("intake", "—"), "pruebas del formulario seguro" if es else "secure form tests"),
               (m.get("ads_rules", "—"), "chequeos de publicidad de abogados" if es else "attorney-advertising checks")]
    met = "".join(f'<li class="card"><p class="price">{escape(str(a))}</p><p>{escape(b)}</p></li>' for a, b in metrics)
    inc = ([("Accesible (WCAG 2.2 AA)", "Probado con axe y con teclado; declaración de accesibilidad incluida."),
            ("Privacidad que se respeta", "Consentimiento con Consent Mode v2 y señal GPC: sin analítica ni publicidad hasta que el visitante decide."),
            ("Bilingüe de verdad", "Español escrito por hablante nativo, no traducción automática; misma información en ambos idiomas."),
            ("Formulario con aprobación", "Validación en el servidor, campo trampa contra bots, sin CAPTCHA; la respuesta la aprueba una persona."),
            ("Reglas del colegio de abogados", "Abogado responsable, avisos requeridos, nada de prometer resultados ni usar «notario»."),
            ("Datos estructurados y perfil de Google", "LegalService / RoofingContractor y guía del perfil de Google como complemento.")] if es else
           [("Accessible (WCAG 2.2 AA)", "Tested with axe and by keyboard; accessibility statement included."),
            ("Privacy that is respected", "Consent Mode v2 consent and the GPC signal: no analytics or ads until the visitor decides."),
            ("Truly bilingual", "Spanish written by a native speaker, not machine translation; same information in both languages."),
            ("Form with approval", "Server-side validation, bot trap field, no CAPTCHA; a person approves the reply."),
            ("Bar advertising rules", "Responsible attorney, required notices, no promised outcomes, no \"notario\"."),
            ("Structured data and Google profile", "LegalService / RoofingContractor markup and a Google Business Profile guide as a complement.")])
    cards = "".join(f'<li class="card"><h3>{escape(a)}</h3><p>{escape(b)}</p></li>' for a, b in inc)
    body = (f'<div class="band"><div class="wrap hero"><div><p class="kicker">{"Webs para despachos y contratistas hispanos en EE. UU." if es else "Websites for Hispanic law offices and contractors in the US"}</p>'
            f'<h1>{"Una web <em>blindada</em>: accesible, privada y bilingüe." if es else "A <em>shielded</em> website: accessible, private and bilingual."}</h1>'
            f'<p>{"Para abogados de inmigración y lesiones, y para contratistas que atienden a clientes en español. Cumple WCAG 2.2 AA, respeta la privacidad del visitante y sigue las reglas de publicidad del colegio de abogados." if es else "For immigration and injury attorneys, and for contractors serving Spanish-speaking clients. Meets WCAG 2.2 AA, respects visitor privacy and follows bar advertising rules."}</p>'
            f'<div class="actions"><a class="btn" href="/demo/ceiba/{"es/" if es else ""}">{"Ver demo: despacho" if es else "See demo: law office"}</a><a class="btn ghost" href="/demo/yaque/{"es/" if es else ""}">{"Ver demo: techos" if es else "See demo: roofing"}</a></div></div>'
            f'<ul class="facts"><li>{"Desde $600 de montaje" if es else "From $600 setup"}</li><li>{"Plan de cuidado: $149/mes" if es else "Care plan: $149/month"}</li><li>{"Entrega en 2–3 semanas" if es else "Delivered in 2–3 weeks"}</li></ul></div></div>'
            f'<div class="wrap"><section aria-labelledby="inc"><h2 id="inc">{"Qué incluye" if es else "What is included"}</h2><ul class="cards">{cards}</ul></section>'
            f'<section aria-labelledby="mt"><h2 id="mt">{"Medido, no prometido" if es else "Measured, not promised"}</h2><ul class="cards">{met}</ul>'
            f'<p class="notice">{"Las cifras salen de pruebas automáticas sobre los dos sitios demo (verificacion/resultados.json). Las reglas de publicidad varían por estado: la lista de control se revisa con el abogado responsable antes de publicar; no es asesoría legal." if es else "Figures come from automated tests on both demo sites (verificacion/resultados.json). Advertising rules vary by state: the checklist is reviewed with the responsible attorney before launch; this is not legal advice."}</p></section>'
            f'<section aria-labelledby="pr"><h2 id="pr">{"Precio" if es else "Pricing"}</h2><ul class="cards"><li class="card"><h3>{"Montaje" if es else "Setup"}</h3><p class="price">$600–1,200</p><p>{"Según páginas e idiomas." if es else "Depends on pages and languages."}</p></li>'
            f'<li class="card"><h3>{"Plan de cuidado" if es else "Care plan"}</h3><p class="price">$149/{"mes" if es else "mo"}</p><p>{"Monitoreo de accesibilidad y seguridad, actualizaciones y cambios menores." if es else "Accessibility and security monitoring, updates and small changes."}</p></li></ul>'
            f'<p><a class="btn" href="{CAL}">{"Agenda 15 minutos" if es else "Book 15 minutes"}</a></p></section></div>')
    path, alt = ("/es/", "/") if es else ("/", "/es/")
    html = page(lang, "jl", path, alt, "Web blindada para despachos y contratistas hispanos" if es else "Shielded websites for Hispanic law offices and contractors",
                "Webs accesibles, privadas y bilingües, con reglas de publicidad de abogados." if es else "Accessible, private, bilingual websites that follow attorney advertising rules.",
                body, nav=[("Demo", f"/demo/ceiba/{'es/' if es else ''}", False)], home=path)
    return html.replace("{FOOT}", "<p>Jeremy López · Jeiperd Solutions</p>")


def privacy(lang):
    es = lang == "es"
    path, alt = ("/es/privacidad/", "/privacy/") if es else ("/privacy/", "/es/privacidad/")
    body = (f'<div class="wrap"><section aria-labelledby="h"><h1 id="h">{"Aviso de privacidad (demo)" if es else "Privacy notice (demo)"}</h1>'
            f'<p>{"Estos sitios demo no usan Google ni otros terceros. Medimos visitas con un píxel propio solo si usted lo acepta. La publicidad personalizada está desactivada salvo que la permita, y si su navegador envía la señal GPC (Global Privacy Control) la tratamos como una solicitud de no vender ni compartir sus datos." if es else "These demo sites use no Google or other third parties. We measure visits with our own pixel only if you accept. Personalized advertising is off unless you allow it, and if your browser sends the GPC (Global Privacy Control) signal we treat it as a request not to sell or share your data."}</p>'
            f'<p>{"El formulario no guarda ni registra sus datos: prepara un borrador que una persona aprueba antes de responder." if es else "The form does not store or log your data: it prepares a draft that a person approves before replying."}</p>'
            f'<h2>{"Su estado actual" if es else "Your current state"}</h2><p>{"Señales de Consent Mode v2 que este navegador envía ahora:" if es else "Consent Mode v2 signals this browser is sending now:"}</p><pre class="state" id="consent-state" aria-live="polite">…</pre>'
            f'<p><button class="btn" type="button" data-open-consent>{"Cambiar preferencias" if es else "Change preferences"}</button></p></section></div>')
    html = page(lang, "jl", path, alt, "Privacidad (demo)" if es else "Privacy (demo)", "Aviso de privacidad de los sitios demo." if es else "Privacy notice for the demo sites.",
                body, consent=True, home="/es/" if es else "/")
    return html.replace("{FOOT}", "<p>Jeremy López · Jeiperd Solutions</p>")


def accessibility(lang):
    es = lang == "es"
    path, alt = ("/es/accesibilidad/", "/accessibility/") if es else ("/accessibility/", "/es/accesibilidad/")
    body = (f'<div class="wrap"><section aria-labelledby="h"><h1 id="h">{"Declaración de accesibilidad" if es else "Accessibility statement"}</h1>'
            f'<p>{"Objetivo: WCAG 2.2 nivel AA. Probado con axe-core en modo claro y oscuro, navegación solo con teclado y zoom al 200 %." if es else "Target: WCAG 2.2 Level AA. Tested with axe-core in light and dark mode, keyboard-only navigation and 200% zoom."}</p>'
            f'<p>{"Si encuentra una barrera, escríbanos y le daremos la información por otro medio en dos días hábiles." if es else "If you find a barrier, write to us and we will provide the information another way within two business days."}</p></section></div>')
    html = page(lang, "jl", path, alt, "Accesibilidad" if es else "Accessibility", "Declaración de accesibilidad." if es else "Accessibility statement.", body, home="/es/" if es else "/")
    return html.replace("{FOOT}", "<p>Jeremy López · Jeiperd Solutions</p>")


FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#16140f"/><path d="M16 5l9 4v7c0 6-4 9-9 11-5-2-9-5-9-11V9z" fill="none" stroke="#e6c072" stroke-width="2.2" stroke-linejoin="round"/><path d="M12 16l3 3 5-6" fill="none" stroke="#e6c072" stroke-width="2.2" stroke-linecap="round"/></svg>'


def main():
    if SITE.exists():
        for child in SITE.iterdir():
            if child.name != ".vercel":
                shutil.rmtree(child) if child.is_dir() else child.unlink()
    SITE.mkdir(exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "consent.js", "form.js"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    shutil.copy(ROOT.parent / "pp11-vigia-externo" / "web" / "theme.js", SITE / "theme.js")
    (SITE / "api").mkdir()
    shutil.copy(ROOT / "functions" / "intake.js", SITE / "api" / "intake.js")
    (SITE / "pixel").mkdir()
    (SITE / "pixel" / "analytics.gif").write_bytes(GIF)
    (SITE / "pixel" / "ads.gif").write_bytes(GIF)
    (SITE / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    pages = {"index.html": case("en"), "es/index.html": case("es"), "privacy/index.html": privacy("en"), "es/privacidad/index.html": privacy("es"),
             "accessibility/index.html": accessibility("en"), "es/accesibilidad/index.html": accessibility("es")}
    for lang in ("en", "es"):
        sub = "es/" if lang == "es" else ""
        pages[f"demo/ceiba/{sub}index.html"] = demo_site("ceiba", CEIBA, lang, "C", "Ceiba Immigration Law (demo)")
        pages[f"demo/yaque/{sub}index.html"] = demo_site("yaque", YAQUE, lang, "Y", "Techos Yaque Roofing (demo)")
    for rel, html in pages.items():
        p = SITE / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(html, encoding="utf-8")
    urls = ["/", "/es/", "/privacy/", "/es/privacidad/", "/accessibility/", "/es/accesibilidad/"]
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /demo/\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    shutil.copy(ROOT / "vercel.json", SITE / "vercel.json")
    print("ok:", len(pages), "páginas en", SITE)


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
