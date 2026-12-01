# AGENTS.md · PP20 Web blindada

## Comandos
| Qué | Comando |
|---|---|
| Sitio | `python scripts/build_site.py` (copia `functions/intake.js` a `site/api/`) |
| Verificación medida | `python scripts/verify.py` (puerto 4340) → `verificacion/resultados.json`; luego `build_site.py` otra vez para mostrar las cifras |
| Pruebas | `node --test tests/intake.test.mjs` y `python -m unittest discover -s tests -t .` |
| Desplegar | `git push` a `main` (Vercel `pp20-web-blindada`, Root Directory `site`, función Node en `site/api/intake.js`) |

Puertos: 4340–4349.

## Reglas
- Nada de terceros en las páginas (CSP `default-src 'self'`). Analítica/publicidad solo tras consentimiento; GPC bloquea publicidad siempre.
- El formulario no guarda ni registra datos personales; el borrador queda "pending_approval". No agregar envío automático.
- Textos del despacho: sin promesas de resultados, sin "experto/especialista", sin "notario"; avisos obligatorios presentes (lo vigila `verify.py`).
- Empresas demo ficticias y marcadas como demo en cada página; páginas `/demo/` con noindex.
- Tokens en 3 capas en `web/site.css`; cada marca redefine solo semánticos; contraste probado por marca y tema.
