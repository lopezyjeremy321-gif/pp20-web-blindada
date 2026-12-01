# Web blindada (PP20) · accesible, privada y bilingüe para despachos y contratistas hispanos

Plantilla y servicio de webs para abogados de inmigración y lesiones y para contratistas que atienden a clientes en español en EE. UU.: **WCAG 2.2 AA**, consentimiento con **Consent Mode v2** que respeta **GPC**, formulario de captación EN/ES con **respuesta aprobada por una persona**, datos estructurados y **reglas de publicidad de abogados**.

Servicio: https://pp20-web-blindada.vercel.app/es/ · demo despacho: https://pp20-web-blindada.vercel.app/demo/ceiba/es/ · demo techos: https://pp20-web-blindada.vercel.app/demo/yaque/es/

> **Son demos**: "Ceiba Immigration Law" y "Techos Yaque Roofing" son empresas ficticias (teléfonos 555, licencia y dirección inventadas). El formulario no guarda datos. Se eligieron nombres inventados para no parecerse a despachos reales de Houston.

![Servicio](docs/capturas/servicio.png)
![Despacho demo](docs/capturas/despacho.png)
![Techos demo en oscuro](docs/capturas/techos-oscuro.png)

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Accesibilidad (axe, 10 páginas × claro/oscuro + banner abierto) | 0 violaciones |
| Foco tapado por el banner de cookies (WCAG 2.4.11, 30 tabulaciones) | 0 |
| Consentimiento: sin decidir / aceptar / rechazar / GPC + aceptar | 4/4 (píxeles reales: ninguno / ambos / ninguno / solo medición) |
| Formulario: validación accesible (resumen con foco, campos marcados) | sí |
| API del formulario (Node: validación, campo trampa, 405, límite por IP, borradores sin promesas) | 6/6 |
| Reglas de publicidad de abogados (avisos requeridos y palabras prohibidas, EN y ES) | 10/10 |
| Datos estructurados (LegalService, RoofingContractor) | completos |
| Formulario en producción (envío real a `/api/intake`) | pendiente de aprobación ✓ · inválido 400 · GET 405 |
| Lighthouse móvil, página del servicio | 100 · 100 · 100 · 100 ([docs/lighthouse](docs/lighthouse)) |
| Lighthouse móvil, sitios demo | rendimiento, accesibilidad y buenas prácticas 100; SEO 66 a propósito (las demos llevan `noindex`) |

![Formulario enviado: confirmación y borrador pendiente de aprobación](docs/capturas/formulario-enviado.png)

## Cómo funciona la privacidad
1. Al cargar: `consent default` con todo **denegado** (analytics, ad_storage, ad_user_data, ad_personalization).
2. "Aceptar" y "Rechazar" tienen el mismo peso visual; "Elegir" permite decidir por separado.
3. Si el navegador envía **GPC**, la publicidad queda denegada siempre y se muestra un aviso.
4. La demo no carga Google: las señales van a `dataLayer` y la "medición" es un píxel propio, para poder medir exactamente qué se envía.

## Cómo correrlo
```
python scripts/build_site.py
python scripts/verify.py
node --test tests/intake.test.mjs
python -m unittest discover -s tests -t .
```

Documentos: [lista de publicidad de abogados](docs/CHECKLIST-PUBLICIDAD-ABOGADOS.md) · [perfil de Google](docs/GUIA-PERFIL-GOOGLE.md) · [textos para plataformas](docs/TEXTOS-PLATAFORMAS.md)

Precio: US$600–1.200 de montaje + plan de cuidado US$149/mes.

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
