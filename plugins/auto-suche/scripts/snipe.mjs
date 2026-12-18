#!/usr/bin/env node
// Kostenloser Snipe-Lauf auf AutoScout24: liest Kriterien als JSON, gibt passende Inserate als JSON aus.
// Aufruf: node snipe.mjs '<kriterien-json>'   oder   node snipe.mjs kriterien.json
// Kriterien (alle optional): make, model (URL-Slugs, z. B. "volkswagen", "golf"), priceFrom, priceTo,
// kmTo, yearFrom, yearTo, zip, radiusKm, fuel ("benzin"|"diesel"|"elektro"), gear ("manuell"|"automatik"),
// onlineSinceDays (1, 3, 7, 14 ...), excludeWords [..], includeWords [..], maxResults, sort ("age"|"price"),
// extraParams (rohe AutoScout24-URL-Parameter, z. B. "&powerfrom=66&powertype=kw").
import { readFileSync, existsSync } from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); }
catch { ({ chromium } = require(require.resolve('playwright', { paths: ['/usr/lib/node_modules', '/usr/local/lib/node_modules', process.cwd()] }))); }

const arg = process.argv[2] || '{}';
const c = JSON.parse(existsSync(arg) ? readFileSync(arg, 'utf8') : arg);
const FUEL = { benzin: 'B', diesel: 'D', elektro: 'E' };
const GEAR = { manuell: 'M', automatik: 'A' };
const DEFAULT_EXCLUDE = ['bastler', 'ohne tüv', 'ohne tuev', 'motorschaden', 'getriebeschaden', 'export', 'defekt', 'unfallwagen', 'für teile', 'fuer teile'];

function buildUrl(page) {
  const path = ['https://www.autoscout24.de/lst', c.make, c.make && c.model].filter(Boolean).join('/');
  const q = new URLSearchParams({ atype: 'C', cy: 'D', ustate: 'N,U', sort: c.sort || 'age', desc: (c.sort || 'age') === 'age' ? '1' : '0', page: String(page) });
  const set = (k, v) => { if (v !== undefined && v !== null && v !== '') q.set(k, String(v)); };
  set('pricefrom', c.priceFrom); set('priceto', c.priceTo); set('kmto', c.kmTo);
  set('fregfrom', c.yearFrom); set('fregto', c.yearTo); set('zip', c.zip); set('zipr', c.radiusKm);
  set('fuel', FUEL[(c.fuel || '').toLowerCase()]); set('gear', GEAR[(c.gear || '').toLowerCase()]);
  set('adage', c.onlineSinceDays);
  return `${path}?${q}${c.extraParams || ''}`;
}

const exclude = [...DEFAULT_EXCLUDE, ...(c.excludeWords || [])].map(w => w.toLowerCase());
const include = (c.includeWords || []).map(w => w.toLowerCase());
const max = c.maxResults || 40;

const browser = await chromium.launch();
const p = await browser.newPage({ locale: 'de-DE', userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36' });
const out = []; const seen = new Set(); let total = null; const firstUrl = buildUrl(1);
try {
  for (let page = 1; page <= 10 && out.length < max; page++) {
    await p.goto(buildUrl(page), { waitUntil: 'domcontentloaded', timeout: 45000 });
    const pp = JSON.parse(await p.$eval('#__NEXT_DATA__', e => e.textContent)).props.pageProps;
    total ??= pp.numberOfResults;
    if (!pp.listings?.length) break;
    for (const x of pp.listings) {
      if (x.isOcs || seen.has(x.id)) continue; // Werbeplätze außerhalb der Suche überspringen
      seen.add(x.id);
      const v = x.vehicle || {}, t = x.tracking || {}, loc = x.location || {};
      if (c.radiusKm && loc.distanceToSearchLocationInKm > c.radiusKm) continue;
      const text = `${x.title} ${v.modelVersionInput || ''} ${v.subtitle || ''}`.toLowerCase();
      if (exclude.some(w => text.includes(w))) continue;
      if (include.length && !include.some(w => text.includes(w))) continue;
      const power = (x.vehicleDetails || []).find(d => /Leistung/.test(d.ariaLabel || ''))?.data;
      out.push({
        id: x.id, titel: `${x.title} ${v.modelVersionInput || ''}`.trim(), preis: x.price?.priceRaw,
        preisBewertung: t.priceLabel || null, km: Number(t.mileage) || null, ez: t.firstRegistration,
        kraftstoff: v.fuel, getriebe: v.transmission, leistung: power || null,
        ort: `${loc.zip || ''} ${loc.city || ''}`.trim(), entfernungKm: loc.distanceToSearchLocationInKm,
        verkaeufer: x.seller?.type === 'Dealer' ? `Händler: ${x.seller.companyName}` : 'Privat',
        kurzinfo: v.subtitle || '', link: `https://www.autoscout24.de${x.url}`,
      });
      if (out.length >= max) break;
    }
  }
} finally { await browser.close(); }
console.log(JSON.stringify({ quelle: 'AutoScout24', suchlink: firstUrl, gesamtLautPortal: total, treffer: out.length, autos: out }, null, 1));
