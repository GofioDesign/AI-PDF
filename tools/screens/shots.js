// Capturas de la tienda con la vista real de la extensión, en los 15 idiomas.
//   node tools/screens/shots.js            -> store/chrome/vista/<idioma>/01-05.png (1280×800, PNG sin alfa)
//   node tools/screens/shots.js es en      -> solo esos idiomas
// Usa un sustituto de chrome.* (i18n, storage) y chats de ejemplo (en español para «es», en inglés para el resto).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const ROOT = path.resolve(__dirname, '..', '..');
const EXT = path.join(ROOT, 'extension');
const OUT = path.join(ROOT, 'store', 'chrome', 'vista');
const VERSION = JSON.parse(fs.readFileSync(path.join(EXT, 'manifest.json'), 'utf8')).version;
const LANGS = fs.readdirSync(path.join(EXT, '_locales')).sort();
const IMG = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(__dirname, 'sunset.jpg')).toString('base64');

const T = {
  es: {
    title: 'Fotografía al atardecer en Tenerife',
    q1: '¿Qué ajustes uso para fotografiar el atardecer desde el Teide?',
    a1: `Con luz de atardecer conviene **subexponer un poco** para no quemar el cielo. Un buen punto de partida:

| Ajuste | Valor | Por qué |
|---|---|---|
| ISO | 100 | Menos ruido en las sombras |
| Diafragma | f/8 | Nitidez de primer plano al horizonte |
| Velocidad | 1/250 s | Congela las nubes en movimiento |
| Balance de blancos | Luz de día | Conserva los naranjas |

![Atardecer desde el Teide](${IMG})

- Dispara en **RAW** para recuperar detalle después.
- Llega 30 minutos antes: la mejor luz dura poco.`,
    q2: '¿Me das un script para renombrar las fotos por fecha?',
    a2: 'Claro. Este script de Python lee la fecha de cada archivo y lo renombra:',
    code: `from pathlib import Path
from datetime import datetime

for foto in sorted(Path("fotos").glob("*.jpg")):
    fecha = datetime.fromtimestamp(foto.stat().st_mtime)
    nuevo = foto.with_name(fecha.strftime("%Y-%m-%d_%H%M%S") + foto.suffix)
    foto.rename(nuevo)
    print(foto.name, "→", nuevo.name)`,
    a2b: 'Ejecútalo en la carpeta que contiene `fotos/`. Si dos fotos tienen la misma hora, añade un contador al nombre.',
    proj: 'Rediseño de la web',
    pq: 'Repasa el estado del rediseño y dime qué falta.',
    pa: 'Quedan **tres tareas**: la portada, el formulario de contacto y las pruebas en móvil. Cada una tiene su hilo.',
    threads: ['Nueva portada con el vídeo', 'Formulario de contacto', 'Pruebas en móvil', 'Textos en inglés'],
    tq: 'Empieza por esta tarea.', ta: 'Hecho. He dejado los cambios en una rama y te paso el enlace.',
    b1: 'Prueba con **f/11** y un trípode: tendrás más profundidad de campo y podrás bajar a 1/60 s sin que salga movida.',
    b2: 'Si prefieres más dramatismo, sube el contraste y usa el balance **Nublado** para calentar todavía más los tonos.',
  },
  en: {
    title: 'Sunset photography in Tenerife',
    q1: 'What settings should I use to photograph the sunset from Mount Teide?',
    a1: `With sunset light it helps to **underexpose slightly** so the sky doesn't blow out. A good starting point:

| Setting | Value | Why |
|---|---|---|
| ISO | 100 | Less noise in the shadows |
| Aperture | f/8 | Sharp from foreground to horizon |
| Shutter speed | 1/250 s | Freezes moving clouds |
| White balance | Daylight | Keeps the oranges |

![Sunset from Mount Teide](${IMG})

- Shoot in **RAW** to recover detail later.
- Arrive 30 minutes early: the best light doesn't last.`,
    q2: 'Can you give me a script to rename the photos by date?',
    a2: 'Sure. This Python script reads each file’s date and renames it:',
    code: `from pathlib import Path
from datetime import datetime

for photo in sorted(Path("photos").glob("*.jpg")):
    date = datetime.fromtimestamp(photo.stat().st_mtime)
    new = photo.with_name(date.strftime("%Y-%m-%d_%H%M%S") + photo.suffix)
    photo.rename(new)
    print(photo.name, "→", new.name)`,
    a2b: 'Run it in the folder that contains `photos/`. If two photos share the same time, add a counter to the name.',
    proj: 'Website redesign',
    pq: 'Review the state of the redesign and tell me what is left.',
    pa: 'There are **three tasks** left: the home page, the contact form and mobile testing. Each one has its own thread.',
    threads: ['New home page with the video', 'Contact form', 'Mobile testing', 'English copy'],
    tq: 'Start with this task.', ta: 'Done. I left the changes on a branch and here is the link.',
    b1: 'Try **f/11** with a tripod: you get more depth of field and can go down to 1/60 s without blur.',
    b2: 'For more drama, raise the contrast and use the **Cloudy** white balance to warm the tones even more.',
  },
};

function docs(c) {
  const date = '2026-12-13T19:02:00.000Z';
  const chat = {
    url: 'https://chatgpt.com/c/demo', site: 'ChatGPT', date, lang: 'en', mode: 'chat', title: c.title,
    messages: [
      { role: 'user', md: c.q1 },
      { role: 'assistant', md: c.a1 },
      { role: 'user', md: c.q2 },
      { role: 'assistant', md: `${c.a2}\n\n\`\`\`python\n${c.code}\n\`\`\`\n\n${c.a2b}` },
    ],
  };
  const branches = { ...chat, branches: [
    { from: 2, messages: [{ role: 'assistant', md: c.b1 }] },
    { from: 2, messages: [{ role: 'assistant', md: c.b2 }] },
  ] };
  const project = {
    url: 'https://claude.ai/code/project/chan_demo', site: 'Claude Code', date, lang: 'en', mode: 'chat', title: c.proj,
    messages: [{ role: 'user', md: c.pq }, { role: 'assistant', md: c.pa }],
    threads: c.threads.map((t) => ({ title: t, messages: [{ role: 'user', md: `${t}. ${c.tq}` }, { role: 'assistant', md: c.ta }] })),
  };
  return { chat, branches, project };
}

const SHOTS = [
  { name: '01-vista', doc: 'chat', local: {} },
  { name: '02-oscuro', doc: 'chat', local: { dark: true }, scroll: 'pre', offset: 420 },
  { name: '03-mis-ias', doc: 'chat', local: {}, click: '#aiEdit' },
  { name: '04-hilos', doc: 'project', local: {}, click: '.pick summary' },
  { name: '05-ramas', doc: 'branches', local: {}, scroll: '.extra', click: '.pick summary' },
];

(async () => {
  const want = process.argv.slice(2);
  const browser = await chromium.launch();
  for (const lang of LANGS.filter((l) => !want.length || want.includes(l))) {
    const msgs = JSON.parse(fs.readFileSync(path.join(EXT, '_locales', lang, 'messages.json'), 'utf8'));
    const d = docs(T[lang] || T.en);
    fs.mkdirSync(path.join(OUT, lang), { recursive: true });
    for (const s of SHOTS) {
      const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1, locale: lang.replace('_', '-') });
      const page = await ctx.newPage();
      page.on('pageerror', (e) => console.log(lang, s.name, 'pageerror', e.message));
      const local = { aiTargets: ['chatgpt', 'claude', 'gemini', 'claudecode'], uses: 1, installDate: Date.now(), ...s.local };
      await page.addInitScript(([doc, msgs, local, lang, version]) => {
        const store = { local, session: { doc_demo: doc } };
        const area = (n) => ({
          get: async (k) => {
            const st = store[n];
            if (k == null) return { ...st };
            if (typeof k === 'string') return k in st ? { [k]: st[k] } : {};
            if (Array.isArray(k)) return Object.fromEntries(k.filter((x) => x in st).map((x) => [x, st[x]]));
            return Object.fromEntries(Object.entries(k).map(([x, v]) => [x, x in st ? st[x] : v]));
          },
          set: async (o) => { Object.assign(store[n], o); },
          remove: async () => {},
        });
        const sub = (k, s) => {
          const e = msgs[k]; if (!e) return '';
          const args = Array.isArray(s) ? s : s == null ? [] : [s];
          let m = e.message.replace(/\$([A-Za-z0-9_]+)\$/g, (all, n) => { const ph = e.placeholders?.[n.toLowerCase()]; return ph ? ph.content : all; });
          args.forEach((v, i) => { m = m.split('$' + (i + 1)).join(String(v)); });
          return m;
        };
        window.chrome = {
          i18n: { getMessage: (k, s) => sub(k, s), getUILanguage: () => lang.replace('_', '-') },
          storage: { local: area('local'), session: area('session'), onChanged: { addListener() {} } },
          runtime: { sendMessage: async () => null, getURL: (x) => x, id: 'demo', getManifest: () => ({ version }) },
          permissions: { request: async () => true, contains: async () => true, remove: async () => true },
          tabs: { create: async () => {} },
        };
      }, [d[s.doc], msgs, local, lang, VERSION]);
      await page.goto('file://' + path.join(EXT, 'print', 'print.html') + '?id=demo');
      await page.waitForTimeout(700);
      await page.addStyleTag({ content: '#reviewBar,#artifactBar,.modal,dialog{display:none!important}' });
      if (s.scroll) await page.evaluate(([sel, off]) => { const el = document.querySelector(sel); if (el) window.scrollTo(0, el.getBoundingClientRect().top + scrollY - off); }, [s.scroll, s.offset || 250]);
      if (s.click) {
        const el = await page.$(s.click);
        if (el) { await el.scrollIntoViewIfNeeded(); await el.click(); } else console.log(lang, s.name, 'no hay', s.click);
      }
      await page.waitForTimeout(250);
      const file = path.join(OUT, lang, `${s.name}.png`);
      await page.screenshot({ path: file });
      // PDF de ejemplo (store/ejemplo.pdf): la vista limpia en español, tal como sale al imprimir
      if (lang === 'es' && s.name === '01-vista') await page.pdf({ path: path.join(ROOT, 'store', 'ejemplo.pdf'), format: 'A4', printBackground: true, margin: { top: '14mm', bottom: '14mm', left: '12mm', right: '12mm' } });
      await ctx.close();
    }
    console.log('OK', lang);
  }
  await browser.close();
  // PNG de 24 bits sin canal alfa, como pide la tienda
  execFileSync('python3', ['-c', `
import sys, glob
from PIL import Image
for f in glob.glob(sys.argv[1] + '/*/*.png'):
    im = Image.open(f)
    if im.mode != 'RGB': im.convert('RGB').save(f, optimize=True)
`, OUT]);
})();
