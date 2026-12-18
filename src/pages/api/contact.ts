// Contact form -> existing Wix Forms -> Wix CRM (contact + submission + the form's own automations).
// Needs (Vercel env vars):
//   WIX_CLIENT_ID          Headless OAuth client ID (Wix dashboard > Settings > Headless settings)
//   WIX_CONTACT_FORM_ID    ID of the Wix form to submit into
//   WIX_CONTACT_FIELD_MAP  JSON mapping our field names to the Wix form's field keys, e.g.
//                          {"firstName":"first_name_261a","lastName":"last_name_36fa","email":"email_a185","phone":"phone_a943","interest":"short_answer_6e2d","message":"long_answer_c7a8"}
// Optional fallback if Wix is not configured or fails:
//   RESEND_API_KEY + CONTACT_TO (+ CONTACT_FROM)  -> emails the lead to NuLife
import type { APIRoute } from 'astro';

export const prerender = false;

const json = (status: number, body: Record<string, unknown>) =>
  new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json' } });

// Defaults for NuLife's Wix (public IDs, not secrets). Vercel env vars override them.
const DEFAULTS: Record<string, string> = {
  WIX_CLIENT_ID: '5a9fae06-99b1-4c84-acf4-201c6bbd4c48',
  WIX_CONTACT_FORM_ID: '79422571-133d-45dd-b807-caa1888ff728',
  WIX_CONTACT_FIELD_MAP: '{"firstName":"first_name_261a","lastName":"last_name_36fa","email":"email_a185","phone":"phone_a943","interest":"short_answer_6e2d","message":"long_answer_c7a8"}',
};
const env = (k: string) => (import.meta.env[k] || process.env[k] || DEFAULTS[k] || '') as string;

// Wix phone fields expect international format: (216) 555-0100 -> +12165550100
const toE164 = (p: string) => {
  const digits = p.replace(/[^\d+]/g, '');
  if (digits.startsWith('+')) return digits;
  const n = digits.replace(/\D/g, '');
  return n.length === 10 ? `+1${n}` : n.length === 11 && n.startsWith('1') ? `+${n}` : p;
};

async function toWix(d: Record<string, string>) {
  const clientId = env('WIX_CLIENT_ID'), formId = env('WIX_CONTACT_FORM_ID');
  if (!clientId || !formId) return { ok: false, reason: 'not-configured' };
  const map: Record<string, string> = JSON.parse(env('WIX_CONTACT_FIELD_MAP') || '{}');
  const tok = await fetch('https://www.wixapis.com/oauth2/token', {
    method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ clientId, grantType: 'anonymous' }),
  });
  if (!tok.ok) return { ok: false, reason: `token ${tok.status}` };
  const { access_token } = await tok.json();
  const submissions: Record<string, string> = {};
  for (const [ours, theirs] of Object.entries(map)) if (d[ours]) submissions[theirs] = ours === 'phone' ? toE164(d[ours]) : d[ours];
  const res = await fetch('https://www.wixapis.com/form-submission-service/v4/submissions', {
    method: 'POST', headers: { 'content-type': 'application/json', authorization: access_token },
    body: JSON.stringify({ submission: { formId, submissions } }),
  });
  if (!res.ok) return { ok: false, reason: `submit ${res.status} ${(await res.text()).slice(0, 300)}` };
  return { ok: true };
}

async function toEmail(d: Record<string, string>) {
  const key = env('RESEND_API_KEY'), to = env('CONTACT_TO');
  if (!key || !to) return { ok: false };
  const lines = Object.entries(d).map(([k, v]) => `${k}: ${v}`).join('\n');
  const res = await fetch('https://api.resend.com/emails', {
    method: 'POST', headers: { authorization: `Bearer ${key}`, 'content-type': 'application/json' },
    body: JSON.stringify({ from: env('CONTACT_FROM') || 'NuLife website <onboarding@resend.dev>', to: [to], reply_to: d.email, subject: `Website enquiry from ${d.firstName || 'visitor'}`, text: lines }),
  });
  return { ok: res.ok };
}

export const POST: APIRoute = async ({ request }) => {
  let d: Record<string, string>;
  try { d = await request.json(); } catch { return json(400, { message: 'Invalid request.' }); }
  if (d.website) return json(200, { ok: true }); // honeypot: bots fill the hidden field
  d = Object.fromEntries(Object.entries(d).map(([k, v]) => [k, String(v ?? '').trim().slice(0, 2000)]));
  if (!d.firstName || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email || '')) return json(400, { message: 'Please add your name and a valid email.' });
  delete d.website;

  try {
    const w = await toWix(d);
    if (w.ok) return json(200, { ok: true });
    console.error('Wix form submit failed:', w.reason);
  } catch (e) { console.error('Wix form submit error', e); }
  try { if ((await toEmail(d)).ok) return json(200, { ok: true }); } catch (e) { console.error('Email fallback error', e); }
  return json(503, { message: 'Sorry, the form is not available right now. Please call (844) 685-4331 or email info@nulifefitnesscamp.com.' });
};
