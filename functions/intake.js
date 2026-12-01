// Función de Vercel: recibe la consulta, valida en el servidor y prepara un borrador de respuesta
// que queda PENDIENTE DE APROBACIÓN HUMANA. No guarda ni registra datos personales (es una demo).
"use strict";

const LIMIT = new Map(); // límite simple por IP en memoria (por instancia)
const MATTERS = {
  ceiba: { asylum: ["asylum", "asilo"], family: ["a family petition", "una petición familiar"], daca: ["a DACA renewal", "una renovación de DACA"],
           work: ["a work visa", "una visa de trabajo"], removal: ["removal defense", "defensa contra deportación"], other: ["your question", "su consulta"] },
  yaque: { repair: ["a roof repair", "una reparación de techo"], replace: ["a roof replacement", "un cambio de techo"],
           inspection: ["a storm inspection", "una inspección por tormenta"], insurance: ["an insurance claim", "un reclamo al seguro"], other: ["your project", "su proyecto"] },
};
const FIRM = { ceiba: "Ceiba Immigration Law (demo)", yaque: "Techos Yaque Roofing (demo)" };
const ERR = {
  en: { name: "Enter your name (2–80 characters)", email: "Enter a valid email", phone: "Enter a valid phone number", matter: "Choose a topic",
        message: "Write 10–1,500 characters without HTML", consent: "Consent is required to contact you", brand: "Unknown form" },
  es: { name: "Escriba su nombre (2–80 caracteres)", email: "Escriba un correo válido", phone: "Escriba un teléfono válido", matter: "Elija un tema",
        message: "Escriba de 10 a 1.500 caracteres sin HTML", consent: "Se necesita su permiso para contactarle", brand: "Formulario desconocido" },
};

const clean = (s, max) => (typeof s === "string" ? s.replace(/[\u0000-\u001f\u007f]/g, " ").trim().slice(0, max + 1) : "");
const hasHtml = (s) => /[<>]/.test(s);

function draft(brand, lang, first, matter) {
  const m = MATTERS[brand][matter][lang === "es" ? 1 : 0];
  if (brand === "ceiba") {
    return lang === "es"
      ? `Hola, ${first}:\n\nGracias por contactar a ${FIRM.ceiba}. Recibimos su consulta sobre ${m}. Una abogada revisará la información y le escribirá en un día hábil para coordinar una consulta.\n\nEste mensaje no crea una relación abogado-cliente. Por favor no envíe documentos confidenciales por este medio.\n\nAtentamente,\nEquipo de ${FIRM.ceiba}`
      : `Hi ${first},\n\nThank you for contacting ${FIRM.ceiba}. We received your inquiry about ${m}. An attorney will review it and write to you within one business day to schedule a consultation.\n\nThis message does not create an attorney-client relationship. Please do not send confidential documents through this channel.\n\nSincerely,\n${FIRM.ceiba} team`;
  }
  return lang === "es"
    ? `Hola, ${first}:\n\nGracias por escribir a ${FIRM.yaque}. Recibimos su solicitud de ${m}. Le llamaremos en un día hábil para coordinar una visita sin costo y darle un presupuesto por escrito.\n\nSaludos,\nEquipo de ${FIRM.yaque}`
    : `Hi ${first},\n\nThanks for reaching out to ${FIRM.yaque}. We received your request for ${m}. We will call you within one business day to schedule a free visit and give you a written estimate.\n\nBest,\n${FIRM.yaque} team`;
}

function validate(b) {
  const lang = b.lang === "es" ? "es" : "en";
  const e = ERR[lang];
  const v = { brand: b.brand, lang, name: clean(b.name, 80), email: clean(b.email, 120), phone: clean(b.phone, 25), matter: b.matter, message: clean(b.message, 1500), consent: b.consent === true };
  const errors = {};
  if (!MATTERS[v.brand]) errors.brand = e.brand;
  if (v.name.length < 2 || v.name.length > 80 || hasHtml(v.name)) errors.name = e.name;
  if (!/^[^@\s<>]+@[^@\s<>]+\.[a-z]{2,}$/i.test(v.email) || v.email.length > 120) errors.email = e.email;
  if (v.phone && !/^[+()\d\s.-]{7,25}$/.test(v.phone)) errors.phone = e.phone;
  if (!MATTERS[v.brand] || !Object.prototype.hasOwnProperty.call(MATTERS[v.brand], v.matter)) errors.matter = e.matter;
  if (v.message.length < 10 || v.message.length > 1500 || hasHtml(v.message)) errors.message = e.message;
  if (!v.consent) errors.consent = e.consent;
  return { v, errors };
}

module.exports = function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") { res.setHeader("Allow", "POST"); return res.status(405).json({ error: "method not allowed" }); }
  const ip = String((req.headers && (req.headers["x-forwarded-for"] || "")) || "").split(",")[0] || "local";
  const now = Date.now();
  const hits = (LIMIT.get(ip) || []).filter((t) => now - t < 60000);
  if (hits.length >= 5) return res.status(429).json({ error: "too many requests" });
  hits.push(now); LIMIT.set(ip, hits);

  const b = req.body && typeof req.body === "object" ? req.body : {};
  // Campo trampa: los bots lo rellenan; se acepta en silencio y se descarta.
  if (typeof b.website === "string" && b.website.trim() !== "") return res.status(200).json({ status: "received" });
  const { v, errors } = validate(b);
  if (Object.keys(errors).length) return res.status(400).json({ errors });

  const first = v.name.split(/\s+/)[0];
  const ref = "DEMO-" + now.toString(36).toUpperCase();
  const es = v.lang === "es";
  const topic = MATTERS[v.brand][v.matter][es ? 1 : 0];
  return res.status(200).json({
    status: "pending_approval",
    ref,
    confirmation: es
      ? `Gracias, ${first}. Recibimos su mensaje (referencia ${ref}). Una persona del equipo lo revisará y le responderá en un día hábil.`
      : `Thank you, ${first}. We received your message (reference ${ref}). A person on the team will review it and reply within one business day.`,
    demo_firm_view: {
      summary: es ? `Nuevo contacto: ${topic}, idioma español, ${v.phone ? "con teléfono" : "sin teléfono"}.` : `New lead: ${topic}, English, ${v.phone ? "phone provided" : "no phone"}.`,
      draft: draft(v.brand, v.lang, first, v.matter),
      approval: "pending",
    },
  });
};

module.exports._test = { validate, draft, LIMIT };
