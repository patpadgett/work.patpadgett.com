
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({args:['--no-sandbox']});
  for (const w of [390, 1366]) {
    const p = await b.newPage({viewport:{width:w, height:900}});
    await p.goto('http://127.0.0.1:8771/index.html#more', {waitUntil:'load'});
    await p.waitForTimeout(800);
    const r = await p.evaluate(() => {
      const sec = document.querySelector('#more');
      const dl = document.querySelector('.apropos');
      const links = [...dl.querySelectorAll('a')].map(a => a.href);
      const over = document.documentElement.scrollWidth > document.documentElement.clientWidth;
      const rect = dl.getBoundingClientRect();
      const txt = sec.innerText.length;
      return {links, over, dlw: Math.round(rect.width), txt, nav: document.querySelector('a[href="#more"]').innerText};
    });
    console.log(w, JSON.stringify(r));
    await p.close();
  }
  await b.close();
})();
