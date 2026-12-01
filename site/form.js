// Formulario de consulta: validación accesible y envío a /api/intake.
// La respuesta al visitante NO es el borrador: el borrador espera aprobación humana (se muestra aparte, como "vista del despacho" de la demo).
(function () {
  "use strict";
  var form = document.getElementById("intake");
  if (!form) return;
  var ES = document.documentElement.lang === "es";
  var summary = document.getElementById("form-errors");
  var list = document.getElementById("form-errors-list");
  var done = document.getElementById("form-done");
  var M = ES ? { name: "Escriba su nombre", email: "Escriba un correo válido, por ejemplo nombre@ejemplo.com", matter: "Elija un tema",
                 message: "Cuéntenos su situación en al menos 10 caracteres", consent: "Marque la casilla para que podamos contactarle", net: "No pudimos enviar el formulario. Intente de nuevo o llámenos." }
             : { name: "Enter your name", email: "Enter a valid email, like name@example.com", matter: "Choose a topic",
                 message: "Tell us about your situation in at least 10 characters", consent: "Check the box so we can contact you", net: "We could not send the form. Please try again or call us." };

  function setErr(id, msg) {
    var f = document.getElementById(id), e = document.getElementById(id + "-err");
    if (f) f.setAttribute("aria-invalid", msg ? "true" : "false");
    if (e) e.textContent = msg || "";
  }
  function validate() {
    var bad = [];
    var v = function (id) { return (document.getElementById(id).value || "").trim(); };
    [["name", v("name").length >= 2], ["email", /^[^@\s<>]+@[^@\s<>]+\.[a-z]{2,}$/i.test(v("email"))], ["matter", !!v("matter")],
     ["message", v("message").length >= 10], ["consent", document.getElementById("consent-contact").checked]].forEach(function (x) {
      var id = x[0] === "consent" ? "consent-contact" : x[0];
      setErr(id, x[1] ? "" : M[x[0]]);
      if (!x[1]) bad.push([id, M[x[0]]]);
    });
    return bad;
  }
  function showErrors(bad) {
    list.textContent = "";
    bad.forEach(function (b) { var li = document.createElement("li"), a = document.createElement("a"); a.href = "#" + b[0]; a.textContent = b[1]; li.appendChild(a); list.appendChild(li); });
    summary.hidden = false; summary.focus();
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var bad = validate();
    if (bad.length) { showErrors(bad); return; }
    summary.hidden = true;
    var data = {
      brand: form.getAttribute("data-brand"), lang: ES ? "es" : "en",
      name: document.getElementById("name").value, email: document.getElementById("email").value, phone: document.getElementById("phone").value,
      matter: document.getElementById("matter").value, message: document.getElementById("message").value,
      consent: document.getElementById("consent-contact").checked, website: document.getElementById("website").value
    };
    var btn = form.querySelector("button[type=submit]"); btn.disabled = true;
    fetch("/api/intake", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) {
        btn.disabled = false;
        if (!res.ok) { showErrors(Object.keys(res.j.errors || { name: M.net }).map(function (k) { return [k === "consent" ? "consent-contact" : k, res.j.errors ? res.j.errors[k] : M.net]; })); return; }
        form.hidden = true;
        document.getElementById("done-msg").textContent = res.j.confirmation;
        var view = document.getElementById("firm-view");
        if (view && res.j.demo_firm_view) { view.hidden = false; document.getElementById("firm-draft").textContent = res.j.demo_firm_view.draft; document.getElementById("firm-summary").textContent = res.j.demo_firm_view.summary; }
        done.hidden = false; done.focus();
      })
      .catch(function () { btn.disabled = false; showErrors([["name", M.net]]); });
  });
})();
