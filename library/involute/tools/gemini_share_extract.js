// Local HTML to turn JSON. Adapted from Claude's KaTeX extraction tool.
// Use only a trusted, saved example. The browser runs without page scripts,
// network access or a persistent profile. The extractor drops link targets.
// This does not remove sensitive text from the displayed content.
const { chromium } = require('playwright');
const fs = require('node:fs');

(async () => {
  const [source, outPath] = process.argv.slice(2);
  if (!source || !outPath) throw new Error('Expected INPUT.html OUTPUT.json');
  const html = fs.readFileSync(source, 'utf8');
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH});
  try {
    const context = await browser.newContext({
      javaScriptEnabled: false,
      offline: true,
      serviceWorkers: 'block',
    });
    await context.route('**/*', route => route.abort());
    const page = await context.newPage();
    await page.setContent(html);
    const turns = await page.evaluate(() => {
      document.querySelectorAll('.katex').forEach(k => {
        const ann = k.querySelector('annotation[encoding="application/x-tex"]');
        // Inside tables the page leaves the MathML (and so the annotation)
        // empty; the TeX is then on the enclosing span's data-math.
        const holder = k.closest('[data-math]');
        const tex = ann && ann.textContent ? ann.textContent
          : holder ? holder.getAttribute('data-math') : k.textContent;
        const parent = k.parentElement;
        if (parent && parent.classList.contains('katex-display')) {
          parent.replaceWith(document.createTextNode('\n$$' + tex + '$$\n'));
        } else {
          k.replaceWith(document.createTextNode('$' + tex + '$'));
        }
      });
      document.querySelectorAll('.cdk-visually-hidden, user-query-file-carousel').forEach(e => e.remove());

      function render(el, indent) {
        let out = '';
        for (const n of el.childNodes) {
          if (n.nodeType === 3) { out += n.textContent; continue; }
          if (n.nodeType !== 1) continue;
          const t = n.tagName.toLowerCase();
          if (/^h[1-6]$/.test(t) || t === 'p') out += '\n' + render(n, indent).trim() + '\n';
          else if (t === 'ul' || t === 'ol') {
            let i = 1;
            for (const li of n.children) {
              if (li.tagName.toLowerCase() !== 'li') continue;
              const mark = t === 'ol' ? (i++) + '. ' : '* ';
              out += '\n' + indent + ' ' + mark + render(li, indent + '   ').trim();
            }
            out += '\n';
          } else if (t === 'pre') out += '\n' + n.innerText + '\n';
          else if (t === 'table') {
            for (const row of n.querySelectorAll('tr')) {
              out += '\n| ' + [...row.children].map(c => render(c, '').trim().replace(/\n/g, ' ')).join(' | ') + ' |';
            }
            out += '\n';
          } else if (t === 'hr') out += '\n---\n';
          else if (t === 'br') out += '\n';
          else if (t === 'blockquote') out += '\n> ' + render(n, indent).trim().replace(/\n/g, '\n> ') + '\n';
          else if (t === 'a') out += n.innerText;
          else out += render(n, indent);
        }
        return out;
      }
      const tidy = s => s.replace(/[ \t]+\n/g, '\n').replace(/\n{2,}/g, '\n').trim();
      const users = [...document.querySelectorAll('user-query')];
      const responses = [...document.querySelectorAll('response-container')];
      if (users.length !== responses.length || !users.length) throw new Error('Expected paired turns');
      const out = [];
      for (let i = 0; i < Math.max(users.length, responses.length); i++) {
        const u = users[i] ? tidy(users[i].innerText) : '';
        const md = responses[i] ? (responses[i].querySelector('.markdown') || responses[i]) : null;
        out.push({ user: u, response: md ? tidy(render(md, '')) : '' });
      }
      return out;
    });
    fs.writeFileSync(outPath, JSON.stringify({turns}, null, 2) + '\n', {flag: 'wx', mode: 0o600});
    console.log('Extracted', turns.length, 'turns');
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e.message); process.exitCode = 1; });
