// Copy the static export (web/out) into the committed site folder that Shadw and Vercel serve.
import fs from 'node:fs';
import path from 'node:path';
const web = path.resolve(import.meta.dirname, '..');
const out = path.join(web, 'out');
const site = path.resolve(web, '..', 'site');
if (!fs.existsSync(path.join(out, 'index.html'))) throw Error('web/out/index.html missing; run next build first');
fs.mkdirSync(site, { recursive: true });
for (const entry of fs.readdirSync(site)) if (entry !== 'vercel.json') fs.rmSync(path.join(site, entry), { recursive: true, force: true });
fs.cpSync(out, site, { recursive: true });
fs.copyFileSync(path.join(web, 'data', 'catalog.json'), path.join(site, 'catalog.json'));
console.log('published', fs.readdirSync(site).length, 'entries to', site);
