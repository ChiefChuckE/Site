// The homepage is served from the worker so it can be updated without re-uploading every asset.
import HOME from "../index.html";

const HOME_HEADERS = {
  "content-type": "text/html; charset=utf-8",
  "cache-control": "public, max-age=0, must-revalidate",
  "X-Frame-Options": "SAMEORIGIN",
  "X-Content-Type-Options": "nosniff",
  "Referrer-Policy": "strict-origin-when-cross-origin",
};

// chiefchucke.com: static site + "Check the Firefighter" signature API
const json = (obj, status = 200, extra = {}) =>
  new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json", "cache-control": "no-store", ...extra } });

async function counts(env) {
  const r = await env.DB.prepare(
    "SELECT COUNT(*) AS total, SUM(role='firefighter') AS ff, SUM(role='dispatcher') AS disp, SUM(role='police') AS pd, SUM(role='ems') AS ems, SUM(role='family') AS fam, SUM(role='veteran') AS vet FROM signatures"
  ).first();
  return { total: r.total || 0, firefighters: r.ff || 0, dispatchers: r.disp || 0, police: r.pd || 0, ems: r.ems || 0, families: r.fam || 0, veterans: r.vet || 0 };
}

const ROLES = new Set(["firefighter", "dispatcher", "police", "ems", "family", "veteran", "supporter"]);

async function sign(request, env) {
  let b;
  try { b = await request.json(); } catch { return json({ ok: false, error: "Something went wrong. Please try again." }, 400); }
  const name = String(b.name || "").trim().slice(0, 80);
  const email = String(b.email || "").trim().toLowerCase().slice(0, 120);
  const zip = String(b.zip || "").trim().slice(0, 5);
  const role = ROLES.has(b.role) ? b.role : "supporter";
  const updates = b.updates ? 1 : 0;
  if (name.length < 2) return json({ ok: false, error: "Please enter your name." }, 400);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return json({ ok: false, error: "Please enter a real email address." }, 400);
  if (!/^\d{5}$/.test(zip)) return json({ ok: false, error: "Please enter your 5-digit ZIP code." }, 400);

  const form = new FormData();
  form.append("secret", env.TURNSTILE_SECRET);
  form.append("response", String(b.token || ""));
  const ip = request.headers.get("CF-Connecting-IP");
  if (ip) form.append("remoteip", ip);
  const v = await (await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: form })).json();
  if (!v.success) return json({ ok: false, error: "We couldn't confirm you're a person. Please reload the page and try again." }, 400);

  let already = false;
  try {
    await env.DB.prepare("INSERT INTO signatures (name, email, zip, role, updates, ip_country) VALUES (?, ?, ?, ?, ?, ?)")
      .bind(name, email, zip, role, updates, request.cf?.country || null).run();
  } catch (e) {
    if (String(e).includes("UNIQUE")) already = true; else return json({ ok: false, error: "Something went wrong. Please try again." }, 500);
  }
  return json({ ok: true, already, ...(await counts(env)) });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/sign" && request.method === "POST") return sign(request, env);
    if (url.pathname === "/api/count") return json(await counts(env), 200, { "cache-control": "public, max-age=30" });
    if (url.pathname.startsWith("/api/")) return json({ ok: false }, 404);
    if (url.pathname === "/ptsd" || url.pathname === "/ptsd/") {
      return Response.redirect("https://myunnormallife.com/front?utm_source=chiefchucke&utm_medium=redirect&utm_campaign=front_s1", 302);
    }
    if (url.pathname === "/podcast" || url.pathname === "/podcast/") {
      return Response.redirect("https://differentfiresamefight.com/podcast", 302);
    }
    if ((url.pathname === "/" || url.pathname === "/index.html") && (request.method === "GET" || request.method === "HEAD")) {
      return new Response(request.method === "HEAD" ? null : HOME, { headers: HOME_HEADERS });
    }
    return env.ASSETS.fetch(request);
  },
};
