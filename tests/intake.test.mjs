// Pruebas de la función /api/intake con el probador nativo de Node: node --test tests/
import { test } from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const handler = require("../functions/intake.js");

function call(body, { method = "POST", ip } = {}) {
  handler._test.LIMIT.clear();
  const res = { code: 0, json: null, headers: {} };
  const r = {
    setHeader: (k, v) => { res.headers[k] = v; },
    status: (c) => { res.code = c; return r; },
    json: (j) => { res.json = j; return r; },
  };
  handler({ method, body, headers: { "x-forwarded-for": ip || "1.2.3.4" } }, r);
  return res;
}

const ok = { brand: "ceiba", lang: "es", name: "Ana Pérez", email: "ana@example.com", phone: "", matter: "daca", message: "Necesito renovar mi DACA este año.", consent: true, website: "" };

test("consulta válida queda pendiente de aprobación, en el idioma pedido", () => {
  const r = call(ok);
  assert.equal(r.code, 200);
  assert.equal(r.json.status, "pending_approval");
  assert.equal(r.json.demo_firm_view.approval, "pending");
  assert.match(r.json.confirmation, /^Gracias, Ana\./);
  assert.match(r.json.demo_firm_view.draft, /no crea una relación abogado-cliente/);
});

test("el borrador nunca promete resultados", () => {
  for (const brand of ["ceiba", "yaque"]) for (const lang of ["en", "es"]) {
    const matter = brand === "ceiba" ? "asylum" : "repair";
    const d = handler._test.draft(brand, lang, "Ana", matter);
    assert.doesNotMatch(d, /guarantee|garantiz|we will win|ganaremos|100 ?%/i);
  }
});

test("campo trampa: se acepta en silencio y no genera borrador", () => {
  const r = call({ ...ok, website: "http://spam.example" });
  assert.equal(r.code, 200);
  assert.equal(r.json.status, "received");
  assert.equal(r.json.demo_firm_view, undefined);
});

test("validación en el servidor", () => {
  const bad = call({ ...ok, email: "no-es-correo", message: "<script>x</script> hola hola", consent: false, matter: "inventado" });
  assert.equal(bad.code, 400);
  for (const k of ["email", "message", "consent", "matter"]) assert.ok(bad.json.errors[k], k);
  assert.equal(call({ ...ok, brand: "otro" }).code, 400);
  assert.equal(call({ ...ok, name: "A".repeat(200) }).code, 400);
});

test("solo POST", () => {
  const r = call(ok, { method: "GET" });
  assert.equal(r.code, 405);
  assert.equal(r.headers.Allow, "POST");
});

test("límite de 5 envíos por minuto por IP", () => {
  handler._test.LIMIT.clear();
  const res = [];
  for (let i = 0; i < 6; i++) {
    const out = { code: 0 };
    const r = { setHeader() {}, status: (c) => { out.code = c; return r; }, json: () => r };
    handler({ method: "POST", body: ok, headers: { "x-forwarded-for": "9.9.9.9" } }, r);
    res.push(out.code);
  }
  assert.deepEqual(res, [200, 200, 200, 200, 200, 429]);
});
