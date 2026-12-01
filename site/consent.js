// Consentimiento con señales de Google Consent Mode v2 y respeto de GPC (Global Privacy Control).
// - Todo empieza denegado. Nada de analítica ni publicidad sin consentimiento.
// - Si el navegador envía GPC, ad_storage / ad_user_data / ad_personalization quedan denegados SIEMPRE.
// - "Rechazar" tiene el mismo peso visual que "Aceptar".
// En esta demo no se carga Google: las señales se escriben en dataLayer y la "analítica" es un píxel propio.
(function () {
  "use strict";
  var ES = document.documentElement.lang === "es";
  var KEY = "consent-v1";
  var GPC = navigator.globalPrivacyControl === true;
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "denied", wait_for_update: 500 });

  function read() { try { return JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) { return null; } }
  function write(c) { try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {} }
  var fired = {};
  function beacon(kind) {
    if (fired[kind]) return;
    fired[kind] = true;
    var img = new Image(1, 1);
    img.alt = "";
    img.src = "/pixel/" + kind + ".gif?p=" + encodeURIComponent(location.pathname);
  }
  function apply(c) {
    var ads = c.ads && !GPC;
    var state = { ad_storage: ads ? "granted" : "denied", ad_user_data: ads ? "granted" : "denied", ad_personalization: ads ? "granted" : "denied",
                  analytics_storage: c.analytics ? "granted" : "denied" };
    gtag("consent", "update", state);
    window.__consent = { choice: c, gpc: GPC, signals: state };
    if (c.analytics) beacon("analytics");
    if (ads) beacon("ads");
    var out = document.getElementById("consent-state");
    if (out) out.textContent = JSON.stringify(window.__consent, null, 2);
  }

  var T = ES ? {
    title: "Tu privacidad", body: "Usamos una medición de visitas solo si la aceptas. La publicidad personalizada está desactivada salvo que la permitas.",
    gpc: "Tu navegador envía la señal GPC: no venderemos ni compartiremos tus datos para publicidad, aunque aceptes.",
    accept: "Aceptar todo", reject: "Rechazar todo", choose: "Elegir", save: "Guardar elección", legend: "Elige qué permites",
    analytics: "Medición de visitas (anónima)", ads: "Publicidad personalizada", more: "Aviso de privacidad"
  } : {
    title: "Your privacy", body: "We measure visits only if you agree. Personalized advertising is off unless you allow it.",
    gpc: "Your browser sends a GPC signal: we will not sell or share your data for advertising, even if you accept.",
    accept: "Accept all", reject: "Reject all", choose: "Choose", save: "Save choice", legend: "Choose what you allow",
    analytics: "Visit measurement (anonymous)", ads: "Personalized advertising", more: "Privacy notice"
  };

  // WCAG 2.4.11 (foco no tapado): mientras el banner está abierto, el navegador desplaza
  // cualquier elemento enfocado para que quede por encima del banner.
  function reserve(b) {
    var h = b.hidden ? "" : (b.offsetHeight + 24) + "px";
    document.documentElement.style.scrollPaddingBottom = h;
    document.body.style.paddingBottom = h; // siempre hay espacio para desplazar lo último por encima del banner
  }
  document.addEventListener("focusin", function (e) {
    var b = document.getElementById("consent");
    if (!b || b.hidden || b.contains(e.target)) return;
    var r = e.target.getBoundingClientRect(), k = b.getBoundingClientRect();
    if (r.bottom > k.top - 8 && r.top < k.bottom) window.scrollBy(0, r.bottom - k.top + 16);
  });
  function banner() {
    var b = document.getElementById("consent");
    if (b) { b.hidden = false; reserve(b); return b; }
    b = document.createElement("section");
    b.id = "consent"; b.className = "consent"; b.setAttribute("aria-labelledby", "consent-title");
    var privacyHref = ES ? "/es/privacidad/" : "/privacy/";
    b.innerHTML = '<h2 id="consent-title"></h2><p id="consent-body"></p><p class="gpc" id="consent-gpc" hidden></p>' +
      '<fieldset id="consent-choose" hidden><legend></legend>' +
      '<div class="check"><input type="checkbox" id="c-analytics"><label for="c-analytics"></label></div>' +
      '<div class="check" id="ads-row"><input type="checkbox" id="c-ads"><label for="c-ads"></label></div></fieldset>' +
      '<div class="actions"><button type="button" class="btn" id="c-accept"></button><button type="button" class="btn" id="c-reject"></button>' +
      '<button type="button" class="btn ghost" id="c-choose" aria-expanded="false" aria-controls="consent-choose"></button>' +
      '<button type="button" class="btn ghost" id="c-save" hidden></button></div><p><a id="c-more"></a></p>';
    document.body.appendChild(b);
    b.querySelector("#consent-title").textContent = T.title;
    b.querySelector("#consent-body").textContent = T.body;
    b.querySelector("legend").textContent = T.legend;
    b.querySelector("label[for=c-analytics]").textContent = T.analytics;
    b.querySelector("label[for=c-ads]").textContent = T.ads;
    b.querySelector("#c-accept").textContent = T.accept;
    b.querySelector("#c-reject").textContent = T.reject;
    b.querySelector("#c-choose").textContent = T.choose;
    b.querySelector("#c-save").textContent = T.save;
    var more = b.querySelector("#c-more"); more.textContent = T.more; more.href = privacyHref;
    if (GPC) { var g = b.querySelector("#consent-gpc"); g.textContent = T.gpc; g.hidden = false; b.querySelector("#ads-row").hidden = true; }
    function decide(c) { c.ts = new Date().toISOString(); write(c); apply(c); b.hidden = true; reserve(b); }
    b.querySelector("#c-accept").addEventListener("click", function () { decide({ analytics: true, ads: !GPC }); });
    b.querySelector("#c-reject").addEventListener("click", function () { decide({ analytics: false, ads: false }); });
    b.querySelector("#c-choose").addEventListener("click", function () {
      var fs = b.querySelector("#consent-choose"); fs.hidden = !fs.hidden;
      this.setAttribute("aria-expanded", String(!fs.hidden)); b.querySelector("#c-save").hidden = fs.hidden;
      reserve(b);
      if (!fs.hidden) b.querySelector("#c-analytics").focus();
    });
    b.querySelector("#c-save").addEventListener("click", function () {
      decide({ analytics: b.querySelector("#c-analytics").checked, ads: !GPC && b.querySelector("#c-ads").checked });
    });
    reserve(b);
    window.addEventListener("resize", function () { reserve(b); });
    return b;
  }

  document.addEventListener("DOMContentLoaded", function () {
    var saved = read();
    if (saved) apply(saved); else { window.__consent = { choice: null, gpc: GPC, signals: "default: all denied" }; banner(); }
    var out = document.getElementById("consent-state");
    if (out) out.textContent = JSON.stringify(window.__consent, null, 2);
    Array.prototype.forEach.call(document.querySelectorAll("[data-open-consent]"), function (el) {
      el.addEventListener("click", function () { var b = banner(); var first = b.querySelector("button"); if (first) first.focus(); });
    });
  });
})();
