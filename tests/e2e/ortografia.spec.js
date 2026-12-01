// Sistema ortográfico da Plau: palavra de uma ou duas letras que abre uma frase
// (A, O, Os, Um, É...) fica presa à palavra seguinte por um espaço inseparável,
// para não sobrar sozinha no fim da linha depois do ponto final.
const { test, expect } = require('./fixtures');

const SOLTA = /[.!?…]["”’)]?\s+[A-Za-zÀ-ÿ]{1,2} /;

for (const path of ['/', '/en.html', '/es.html', '/historia.html', '/historia-en.html', '/historia-es.html', '/sinal.html']) {
  test(`nenhuma palavra curta sobra depois do ponto final em ${path}`, async ({ page }) => {
    await page.goto(path);
    await page.waitForLoadState('load');
    const soltas = await page.evaluate((source) => {
      const pattern = new RegExp(source);
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      const found = [];
      for (let node = walker.nextNode(); node; node = walker.nextNode()) {
        if (node.parentElement.closest('script, style')) continue;
        const match = node.data.match(pattern);
        if (match) found.push(node.data.slice(Math.max(0, match.index - 30), match.index + 40));
      }
      return found;
    }, SOLTA.source);
    expect(soltas).toEqual([]);
  });
}
