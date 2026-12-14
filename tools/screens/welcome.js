// Capturas de la bienvenida: `node tools/screens/welcome.js [idiomas]`
// → store/bienvenida/<idioma>/01-04.png (un paso por pantalla) y 05-listo.png
// (pantalla final). Por defecto, es y en. Stub de chrome.* como en shots.js.
'use strict';
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');
const EXT = path.join(ROOT, 'extension');
const OUT = path.join(ROOT, 'store', 'bienvenida');
const VERSION = JSON.parse(fs.readFileSync(path.join(EXT, 'manifest.json'), 'utf8')).version;
const LANGS = process.argv.length > 2 ? process.argv.slice(2) : ['es', 'en'];
const NAMES = ['01-fijar', '02-mis-ias', '03-abrir-chat', '04-guardar', '05-listo'];

(async () => {
  const browser = await chromium.launch({ executablePath: fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined });
  for (const lang of LANGS) {
    const msgs = JSON.parse(fs.readFileSync(path.join(EXT, '_locales', lang, 'messages.json'), 'utf8'));
    fs.mkdirSync(path.join(OUT, lang), { recursive: true });
    for (let i = 0; i < NAMES.length; i++) {
      const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 }, locale: lang.replace('_', '-'), reducedMotion: 'reduce' });
      const page = await ctx.newPage();
      page.on('pageerror', (e) => console.log(lang, NAMES[i], 'pageerror', e.message));
      await page.addInitScript(([msgs, lang, version, pinned]) => {
        const st = { aiTargets: ['chatgpt', 'claude', 'gemini', 'claudecode'] };
        const local = {
          get: async (k) => (k && typeof k === 'object' && !Array.isArray(k)) ? Object.fromEntries(Object.entries(k).map(([x, v]) => [x, x in st ? st[x] : v])) : { ...st },
          set: async (o) => { Object.assign(st, o); }, remove: async () => {},
        };
        const sub = (k, s) => {
          const e = msgs[k]; if (!e) return '';
          const args = Array.isArray(s) ? s : s == null ? [] : [s];
          let m = e.message.replace(/\$([A-Za-z0-9_]+)\$/g, (all, n) => { const ph = e.placeholders?.[n.toLowerCase()]; return ph ? ph.content : all; });
          args.forEach((v, i) => { m = m.split('$' + (i + 1)).join(String(v)); });
          return m;
        };
        window.chrome = {
          i18n: { getMessage: (k, s) => sub(k, s), getUILanguage: () => lang.replace('_', '-') },
          storage: { local, session: local, onChanged: { addListener() {} } },
          runtime: { sendMessage: async () => null, getURL: (x) => x, id: 'demo', getManifest: () => ({ version }), onMessage: { addListener() {} } },
          permissions: { request: async () => true, contains: async () => true, remove: async () => true },
          action: { getUserSettings: async () => ({ isOnToolbar: pinned }), onUserSettingsChanged: { addListener() {} } },
          sidePanel: { setOptions: async () => {}, open: async () => {} },
          windows: { getCurrent: async () => ({ id: 1 }) },
          tabs: { create: async () => {} },
        };
      }, [msgs, lang, VERSION, false]);
      await page.goto('file://' + path.join(EXT, 'welcome', 'welcome.html'));
      await page.waitForTimeout(500);
      await page.evaluate((i) => window.wizard.show(i), i);
      await page.waitForTimeout(900);
      await page.evaluate(() => window.scrollTo(0, 0));
      await page.screenshot({ path: path.join(OUT, lang, NAMES[i] + '.png') });
      await ctx.close();
    }
    console.log('OK', lang);
  }
  await browser.close();
})();
