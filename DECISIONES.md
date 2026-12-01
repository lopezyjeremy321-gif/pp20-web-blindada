# Decisiones · PP20

1. **Nombres inventados** ("Ceiba Immigration Law", "Techos Yaque Roofing") en lugar de "Despacho Rivera"/"Techos Cibao" de la especificación: en Houston y Orlando existen negocios reales con nombres parecidos y una demo no debe confundirse con ellos.
2. **Sin Google en la demo.** Las señales de Consent Mode v2 se escriben en `dataLayer` igual que con gtag, pero la medición es un píxel propio: así se puede probar exactamente qué sale en cada escenario.
3. **GPC = no vender ni compartir.** Bloquea las tres señales de publicidad siempre; la medición de visitas sigue la elección del visitante.
4. **Banner no modal y accesible:** aceptar y rechazar con el mismo peso; para WCAG 2.4.11 la página se desplaza si el foco cae debajo del banner.
5. **Formulario sin CAPTCHA** (WCAG 3.3.8): campo trampa + validación y límite en el servidor.
6. **El visitante no ve el borrador**; recibe una confirmación. El borrador se muestra aparte como "vista de la oficina (demo)" para enseñar el flujo de aprobación.
7. **Tres marcas, una plantilla:** Libre Bodoni para el despacho (sobria, jurídica), Bebas Neue para techos (cartel de obra), Source Sans 3 para leer en ambos.
