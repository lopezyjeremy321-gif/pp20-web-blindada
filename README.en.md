# Shielded website (PP20) · accessible, private and bilingual for Hispanic law offices and contractors

Website template and service for immigration and injury attorneys and contractors serving Spanish-speaking clients in the US: **WCAG 2.2 AA**, **Consent Mode v2** consent that honors **GPC**, EN/ES intake form with **replies approved by a person**, structured data and **attorney advertising rules**.

Service: https://pp20-web-blindada.vercel.app/ · law office demo: https://pp20-web-blindada.vercel.app/demo/ceiba/ · roofing demo: https://pp20-web-blindada.vercel.app/demo/yaque/

| Check | Result |
|---|---|
| Accessibility (axe, 10 pages × light/dark + open banner) | 0 violations |
| Focus obscured by the cookie banner (WCAG 2.4.11) | 0 |
| Consent scenarios (no choice / accept / reject / GPC + accept) | 4/4 measured by real pixel requests |
| Intake API tests (Node) | 6/6 |
| Attorney advertising checks (EN and ES) | 10/10 |

Demo businesses are fictional. The form stores nothing.

```
python scripts/build_site.py && python scripts/verify.py
node --test tests/intake.test.mjs
```

Author: Jeremy López · Jeiperd Solutions · Español: [README.md](README.md) · MIT License
