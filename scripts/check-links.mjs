// Launch check: every old URL must land on a 200 page in one hop (or be served directly).
// Usage: node scripts/check-links.mjs [https://www.nulifefitnesscamp.com]
import { readFileSync } from 'node:fs';

const BASE = (process.argv[2] || 'https://www.nulifefitnesscamp.com').replace(/\/$/, '');
const rows = readFileSync(new URL('../docs/url-map.csv', import.meta.url), 'utf8').trim().split('\n').slice(1)
  .map((l) => l.split(',')).filter(([src]) => !src.includes(':') && !src.startsWith('/api') && !src.startsWith('/keystatic'));

let fail = 0, pending = 0;
for (const [src, expected] of rows) {
  const r = await fetch(BASE + src, { redirect: 'manual' });
  const raw = r.headers.get('location') || '';
  const loc = raw ? new URL(raw, BASE + src).href : '';
  let ok, note;
  if (expected === src) { ok = r.status === 200; note = `${r.status}`; }
  else {
    const want = expected.startsWith('http') ? expected : BASE + expected;
    ok = [301, 308].includes(r.status) && loc.replace(/\/$/, '') === want.replace(/\/$/, '');
    if (ok) {
      try { const f = await fetch(want, { redirect: 'manual' }); ok = f.status === 200; note = `${r.status} -> ${want} (${f.status})`; }
      catch (e) { if (want.includes('members.nulifefitnesscamp.com')) { pending++; note = `${r.status} -> ${want} (members address not live yet)`; } else { ok = false; note = `${r.status} -> ${want} (${e.cause?.code || e.message})`; } }
    }
    else note = `${r.status} -> ${loc || '(none)'} expected ${want}`;
  }
  if (!ok) fail++;
  console.log(`${ok ? 'OK  ' : 'FAIL'} ${src}  ${note}`);
}
console.log(`\n${rows.length - fail}/${rows.length} passed${pending ? ` (${pending} go to the members address, which goes live at launch)` : ''}`);
process.exit(fail ? 1 : 0);
