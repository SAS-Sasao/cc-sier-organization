// 生成 HTML のスクリーンショット撮影 + 視覚的な崩れの機械検査。
//
// 使い方: node capture.mjs <htmlDir> <outDir>
//
// 「目視確認」を人（または AI）がやる前に、目で見れば分かるが文章では検出できない
// 種類の崩れを機械で拾う。実例として 2026-12-07 に、生成器が SVG をエスケープして
// 図が文字列として出る不具合があった。HTML の文字列検査では気づけたが、
// 「図が潰れている」「表が画面からはみ出す」はレンダリングしないと分からない。
import { chromium } from 'playwright';
import { readdirSync, readFileSync, mkdirSync, writeFileSync } from 'node:fs';
import { join, resolve, basename } from 'node:path';
import { pathToFileURL } from 'node:url';

const htmlDir = resolve(process.argv[2] ?? 'docs/erp');
const outDir = resolve(process.argv[3] ?? '.visual-check');

const VIEWS = [
  { name: 'desktop-light', width: 1280, height: 900, scheme: 'light' },
  { name: 'desktop-dark', width: 1280, height: 900, scheme: 'dark' },
  { name: 'mobile-light', width: 390, height: 844, scheme: 'light' },
];

// ノートパソコン（1366×768 と 1536×960）で、ブラウザの枠を除いた表示域。どの図も、この中に全体が入ること
// 1440×813 は、その間の大きさ。高さに余りがあり、横長の図の大きさが幅で決まる
const NOTES = [{ width: 1366, height: 625 }, { width: 1440, height: 813 }, { width: 1536, height: 785 }];
// 縮めた後の箱の名前の下限（px）。これより小さくなる図は横長に組み直す
const NAME_MIN = 9;
// 下限の例外の一覧（uid → [下限の px, 理由]）。図の道具（erp_parts.py）と同じ物を読む。図に書いてある数は信じない
const SMALL_OK = JSON.parse(readFileSync(new URL('./small-ok.json', import.meta.url), 'utf8'));
// 図の中の一番小さい字（図の座標での px）。図の道具の SUB と同じ
const TEXT_MIN = 12;
// 字と背景の明るさの比の下限（WCAG 2.x の AA）
const CONTRAST_MIN = 4.5;
// この幅（px）を超える画面では、白い紙を広げて横長の図に使う。文章と表は TEXT_WIDTH のまま
const PAPER = 1366;
const TEXT_WIDTH = 1114;
// そのときの白い紙の幅。どの頁も同じにする（頁を移っても枠が動かない。横長の図が使える幅もこれで決まる）
const paperAt = (w) => (w < 1536 ? w - 40 : Math.min(w - 96, 1780));
// 「拡大」で開いた図の字。ノートパソコンとスマートフォンで見る。初めは一番小さい字でも ZOOM_TEXT（px）以上で、
// 幅 ZOOM_BASE の図を画面の幅いっぱいに出した大きさより小さくしない。最大は、その ZOOM_MAX 倍まで大きくできること
const ZOOMED = [...NOTES, { width: 390, height: 844 }];
const ZOOM_TEXT = 14, ZOOM_BASE = 1084, ZOOM_MAX = 4;
// ブラウザの倍率。この倍率に上げたら、図の字も縮めない大きさ × 倍率になること
const SCALES = [1.5, 2];

// 図の「拡大」のボタンが図の字に重ならないかを見る幅。1100px 未満では、図は横に送って見る
const ZOOM_WIDTHS = [390, 1024, 1366, 1536];

/** ページ内で測る。レンダリングしないと分からないものだけを見る。 */
function probe() {
  const doc = document.documentElement;
  const vw = doc.clientWidth;

  // 図: 描画サイズが 0 → 壊れている（エスケープ・viewBox 欠落など）
  // 並べ方の切り替えで隠れている図は、ここでは数えず、ボタンを押して別に確かめる
  const hidden = (s) => s.closest('.fig-switch') && getComputedStyle(s.closest('.fig')).display === 'none';
  const svgs = [...document.querySelectorAll('svg')].filter((s) => !hidden(s)).map((s) => {
    const r = s.getBoundingClientRect();
    return { w: Math.round(r.width), h: Math.round(r.height), label: s.getAttribute('aria-label') };
  });

  // 表: 親のスクロール領域に収まっているか（はみ出しは横スクロール容器で吸収する設計）
  const tables = [...document.querySelectorAll('table')].map((t) => {
    const wrap = t.closest('.table-wrap');
    return {
      scrollable: !!wrap && wrap.scrollWidth > wrap.clientWidth + 1,
      wrapped: !!wrap,
      overflowsViewport: t.getBoundingClientRect().right > vw + 1 && !wrap,
    };
  });

  // ページ自体が横スクロールしていたら崩れ
  const bodyOverflow = Math.max(doc.scrollWidth, document.body.scrollWidth) > vw + 1;

  return {
    svgs,
    tables,
    bodyOverflow,
    scrollWidth: Math.max(doc.scrollWidth, document.body.scrollWidth),
    viewportWidth: vw,
    height: doc.scrollHeight,
  };
}

/** 字と背景の明るさの比（WCAG 2.x）が min を下回る字を探す。図の字は、左・中・右の 3 点で、下に重なる塗りを順に重ねた色と比べる。 */
function faint(min) {
  const cx = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  const memo = {};
  const rgba = (c) => memo[c] ??= (() => {                 // color-mix や color(srgb …) も、塗ってから読む
    cx.clearRect(0, 0, 1, 1); cx.fillStyle = c; cx.fillRect(0, 0, 1, 1);
    const d = cx.getImageData(0, 0, 1, 1).data;
    return [d[0], d[1], d[2], d[3] / 255];
  })();
  const over = (a, b) => [0, 1, 2].map((i) => a[i] * a[3] + b[i] * (1 - a[3])).concat(1);
  const lum = (c) => {
    const [r, g, b] = c.slice(0, 3).map((v) => (v / 255 <= 0.03928 ? v / 255 / 12.92 : ((v / 255 + 0.055) / 1.055) ** 2.4));
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  };
  const ratio = (a, b) => (Math.max(lum(a), lum(b)) + 0.05) / (Math.min(lum(a), lum(b)) + 0.05);
  const under = (el) => {                                  // HTML の要素の下に見える色
    const st = [];
    for (let e = el; e; e = e.parentElement) { const c = rgba(getComputedStyle(e).backgroundColor); if (c[3]) st.push(c); if (c[3] === 1) break; }
    return st.reverse().reduce((bg, c) => over(c, bg), [255, 255, 255, 1]);
  };
  const word = (s) => /[\p{L}\p{N}]/u.test(s);             // 絵文字だけの印は、字の色で塗られない
  const seen = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const clear = (e) => { let k = 1; for (let p = e; p; p = p.parentElement) k *= getComputedStyle(p).opacity; return k; };      // 親の透かしも掛ける
  const bad = [];
  const judge = (text, fg, bgs) => {                       // bgs: 字の左・中・右の下の色。null は絵か色の移り変わり
    const at = { text: text.trim().slice(0, 24) };
    if (bgs.includes(null)) { bad.push(at); return; }
    const k = Math.min(...bgs.map((bg) => ratio(over(fg, bg), bg)));
    if (k < min) bad.push({ ...at, k: Math.floor(k * 100) / 100 });
  };
  const ink = (e, c, fill = 1) => { const f = [...rgba(c)]; f[3] *= fill * clear(e); return f; };
  const texts = (root) => { const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), out = []; while (w.nextNode()) if (word(w.currentNode.data)) out.push(w.currentNode); return out; };

  for (const t of texts(document.body)) {
    const e = t.parentElement;
    if (!e.closest('svg,script,style,noscript') && seen(e)) judge(t.data, ink(e, getComputedStyle(e).color), [under(e)]);
  }
  for (const s of document.querySelectorAll('.fig>svg')) {
    const w = s.closest('.fig-switch');
    if (w) w.querySelectorAll('.fig-tabs button')[[...w.querySelectorAll(':scope > .fig')].indexOf(s.parentElement)]?.click();
    const base = under(s.parentElement), paint = [];
    for (const e of s.querySelectorAll('rect,path,polygon,circle,ellipse,image,text')) {      // 書いた順 = 重なる順
      if (e.closest('defs,symbol,clipPath')) continue;
      const cs = getComputedStyle(e);
      const put = (c) => paint.push({ q: e, c, b: e.getBoundingClientRect(), m: e.getScreenCTM().inverse() });      // 枠は 1 度だけ測る（字ごとに測ると、全部の頁で 10 分を超える）
      if (e.tagName === 'image') put(null);
      else if (e.tagName !== 'text') { if (cs.fill !== 'none') put(cs.fill.startsWith('url(') ? null : ink(e, cs.fill, cs.fillOpacity)); }
      else for (const t of seen(e) ? texts(e) : []) {       // tspan ごとに色が違うことがある
        const g = document.createRange(); g.selectNodeContents(t);
        const r = g.getBoundingClientRect(), own = getComputedStyle(t.parentElement);
        const bgs = [0.02, 0.5, 0.98].map((k) => {
          const x = r.x + r.width * k, y = r.y + r.height / 2;
          return paint.reduce((bg, { q, c, b, m }) => {
            if (x < b.left || x > b.right || y < b.top || y > b.bottom) return bg;
            if (q.tagName !== 'image' && !q.isPointInFill(new DOMPoint(x, y).matrixTransform(m))) return bg;
            return c === null || (bg === null && c[3] < 1) ? null : over(c, bg ?? base);
          }, base);
        });
        judge(t.data, ink(t.parentElement, own.fill, own.fillOpacity), bgs);
      }
    }
  }
  return bad;
}

/** 並べ方の切り替え: 名前のボタンを押すと、その図だけが見え、押した状態が読み上げに伝わるか。 */
function pressSwitch([n, k]) {
  const w = document.querySelectorAll('.fig-switch')[n];
  const tabs = [...w.querySelectorAll('.fig-tabs button')];
  const figs = [...w.querySelectorAll(':scope > .fig')];
  tabs[k]?.click();
  const seen = figs.map((f) => f.getBoundingClientRect().height > 0 && f.querySelector('svg').getBoundingClientRect().height > 0);
  const pressed = tabs.map((b) => b.getAttribute('aria-pressed') === 'true');
  const only = (a) => a.length === figs.length && a.every((v, i) => v === (i === k));
  return { count: figs.length, ok: only(seen) && only(pressed) };
}

/** 図を 1 枚ずつ（切り替えで隠れている図は出してから）、上の帯・ボタン・枠を含めた高さと、表示の箱の名前の大きさを測る。 */
function oneScreen() {
  // 図の座標での字の大きさ。tspan と、縮める変形も含める
  const px = (t, s) => {
    const a = t.getScreenCTM(), b = s.getScreenCTM();
    return Math.round(parseFloat(getComputedStyle(t).fontSize) * Math.hypot(a.a, a.b) / Math.hypot(b.a, b.b) * 10) / 10;
  };
  const icon = (t) => t.matches('g .mk') && t.textContent.length === 1;      // 図の道具が付けた、アイコンの 1 文字の印（社外の人の「外」）
  const bar = document.querySelector('.topbar')?.getBoundingClientRect().height ?? 0;
  return [...document.querySelectorAll('.fig>svg')].map((s) => {
    const w = s.closest('.fig-switch');
    if (w) w.querySelectorAll('.fig-tabs button')[[...w.querySelectorAll(':scope > .fig')].indexOf(s.parentElement)]?.click();
    const r = s.getBoundingClientRect();
    const k = Math.min(r.width / s.viewBox.baseVal.width, r.height / s.viewBox.baseVal.height);
    return {
      label: (s.getAttribute('aria-label') ?? '').slice(0, 20),
      height: Math.round(bar + (w ?? s.parentElement).getBoundingClientRect().height),
      k,
      full: s.dataset.small ? parseFloat(getComputedStyle(s).maxWidth) / s.viewBox.baseVal.width : 1,      // 縮めないときの倍率。例外の図のほかは、どれも等倍
      name: Number(s.dataset.name),              // 図の道具が書いた、一番小さい箱の名前の大きさ
      width: Math.round(r.width),
      long: s.viewBox.baseVal.width > r.width + 1 && s.viewBox.baseVal.width > 1084,
      names: [...s.querySelectorAll('text.nm')].map((t) => px(t, s)),        // 図の道具が印を付けた、箱の名前
      bold: [...s.querySelectorAll('text[font-weight="700"]')].filter((t) => !icon(t)).map((t) => px(t, s)),
      least: Math.min(...[...s.querySelectorAll('text,tspan')].filter((t) => !icon(t)).map((t) => px(t, s))),
      small: s.dataset.small ?? null,
      own: !!s.dataset.small && !!s.querySelector(`#a${CSS.escape(s.dataset.small)}`),      // 図の中の矢じりの id が、名乗った uid と合うか
    };
  });
}

/** 文章・見出し・表の、いちばん広い物の幅。 */
function textWidth() {
  return Math.round(Math.max(0, ...[...document.querySelectorAll('.wrap>p,.wrap>h2,.wrap>h3,.wrap>ul,.wrap>ol,.wrap>.table-wrap')].map((e) => e.getBoundingClientRect().width)));
}

/** 図を 1 枚ずつ「拡大」で開き、初め・最大・最小の倍率（図の 1 目盛りが何 px か）を測る。room は図を置ける幅。 */
function openZoom() {
  const ov = document.getElementById('figOverlay'), bar = document.getElementById('figBar');
  return [...document.querySelectorAll('.fig>svg')].map((s) => {
    const w = s.closest('.fig-switch');
    if (w) w.querySelectorAll('.fig-tabs button')[[...w.querySelectorAll(':scope > .fig')].indexOf(s.parentElement)]?.click();
    const label = (s.getAttribute('aria-label') ?? '').slice(0, 20);
    const at = (e) => e.getBoundingClientRect().width / s.viewBox.baseVal.width;
    const page = at(s);
    s.parentElement.querySelector('.fig-zoom')?.click();
    const big = ov?.querySelector('svg');
    if (!big) return { label };
    const first = at(big);
    const push = (d) => { for (let i = 0, last = -1; i < 80 && at(big) !== last; i++) { last = at(big); bar.querySelector(`[data-z="${d}"]`).click(); } return at(big); };
    const got = { label, page, first, max: push('+'), min: push('-') * s.viewBox.baseVal.width, room: ov.clientWidth - 40,
      least: Math.min(...[...big.querySelectorAll('text:not(.mk)')].map((t) => parseFloat(getComputedStyle(t).fontSize))) };
    document.getElementById('figClose').click();
    return got;
  });
}

/** 図の枠（.fig）の外にある図。枠の外だと、大きさも「拡大」のボタンも確かめられない。 */
function outside() {
  return [...document.querySelectorAll('svg[role="img"]')].filter((s) => !s.matches('.fig>svg'))
    .map((s) => (s.getAttribute('aria-label') ?? '').slice(0, 20));
}

/** 図を 1 枚ずつ（切り替えで隠れている図は出してから）、「拡大」のボタンと重なる字を探す。 */
function underZoom() {
  const bad = [];
  document.querySelectorAll('.fig>svg').forEach((s) => {
    const w = s.closest('.fig-switch');
    if (w) w.querySelectorAll('.fig-tabs button')[[...w.querySelectorAll(':scope > .fig')].indexOf(s.parentElement)]?.click();
    const b = s.parentElement.querySelector('.fig-zoom')?.getBoundingClientRect();
    const name = (s.getAttribute('aria-label') ?? '').slice(0, 20);
    if (!b?.width) { bad.push(`${name}: ボタンが見えない`); return; }
    const hit = [...s.querySelectorAll('text'), ...(w?.querySelectorAll('.fig-tabs button') ?? [])].filter((t) => {
      const r = t.getBoundingClientRect();
      return r.left < b.right && r.right > b.left && r.top < b.bottom && r.bottom > b.top;
    });
    if (hit.length) bad.push(`${name}: ${hit.map((t) => t.textContent.slice(0, 24)).join(' / ')}`);
  });
  return bad;
}

// 1 階層下のシリーズ（docs/erp/basics 等）も撮る。
// 上位だけ見ていると、本数が増えるシリーズ側の崩れに気づけない。
const files = readdirSync(htmlDir, { withFileTypes: true }).flatMap((e) => {
  if (e.isFile() && e.name.endsWith('.html')) return [e.name];
  if (e.isDirectory()) {
    return readdirSync(join(htmlDir, e.name))
      .filter((f) => f.endsWith('.html'))
      .map((f) => `${e.name}/${f}`);
  }
  return [];
}).sort();
if (files.length === 0) {
  console.error(`HTML が無い: ${htmlDir}`);
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });

const browser = await chromium.launch();
const findings = [];
const shots = [];

for (const file of files) {
  const url = pathToFileURL(join(htmlDir, file)).href;
  const slug = file.replace(/\//g, '__').replace(/\.html$/, '');

  for (const v of VIEWS) {
    const ctx = await browser.newContext({
      viewport: { width: v.width, height: v.height },
      colorScheme: v.scheme,
      deviceScaleFactor: 1,
    });
    const page = await ctx.newPage();
    const consoleErrors = [];
    page.on('console', (m) => m.type() === 'error' && consoleErrors.push(m.text()));
    page.on('pageerror', (e) => consoleErrors.push(String(e)));

    await page.goto(url, { waitUntil: 'load' });
    const r = await page.evaluate(probe);

    // 全面（通し確認用）と、ファーストビュー（配色・字送り・表の見え方の確認用）。
    // 全面だけだと縦 7,000px を超えて縮小表示になり、細部が見えない。
    const shot = join(outDir, `${slug}__${v.name}__full.png`);
    await page.screenshot({ path: shot, fullPage: true });
    shots.push(shot);

    const fold = join(outDir, `${slug}__${v.name}__fold.png`);
    await page.screenshot({ path: fold, fullPage: false });
    shots.push(fold);

    // 部品ショット: 一番行数の多い表と、各図。
    // ページ全体のショットは縦 5,000px を超えて縮小され、罫線やバッジの細部が見えない。
    if (v.name !== 'mobile-light') {
      const big = await page.evaluate(() => {
        const ws = [...document.querySelectorAll('.table-wrap')];
        if (!ws.length) return -1;
        let bi = 0, bn = -1;
        ws.forEach((w, i) => {
          const n = w.querySelectorAll('tbody tr').length;
          if (n > bn) { bn = n; bi = i; }
        });
        return bn >= 3 ? bi : -1;
      });
      if (big >= 0) {
        const el = page.locator('.table-wrap').nth(big);
        const shot2 = join(outDir, `${slug}__${v.name}__table.png`);
        await el.screenshot({ path: shot2 }).then(() => shots.push(shot2)).catch(() => {});
      }
      const seen = page.locator('svg:visible');
      const nsvg = await seen.count();
      for (let i = 0; i < Math.min(nsvg, 6); i++) {
        const shot3 = join(outDir, `${slug}__${v.name}__fig${i + 1}.png`);
        await seen.nth(i).screenshot({ path: shot3 })
          .then(() => shots.push(shot3)).catch(() => {});
      }
    }

    const where = `${file} [${v.name}]`;
    for (let n = 0; n < (await page.locator('.fig-switch').count()); n++) {
      for (let k = 0, c = 1; k < c; k++) {
        const got = await page.evaluate(pressSwitch, [n, k]);
        c = got.count;
        if (!got.ok) findings.push(`FAIL ${where} 切り替え #${n + 1} の ${k + 1} 番目のボタンで、その図だけが見える状態にならない`);
        const shot4 = join(outDir, `${slug}__${v.name}__switch${n + 1}-${k + 1}.png`);
        await page.locator('.fig-switch').nth(n).screenshot({ path: shot4 }).then(() => shots.push(shot4)).catch(() => {});
      }
    }
    if (r.bodyOverflow) {
      findings.push(`FAIL ${where} 横スクロールが発生（${r.scrollWidth}px > ${r.viewportWidth}px）`);
    }
    r.svgs.forEach((s, i) => {
      if (s.w === 0 || s.h === 0) {
        findings.push(`FAIL ${where} 図 #${i + 1} の描画サイズが 0（${s.label ?? 'aria-label なし'}）`);
      }
    });
    r.tables.forEach((t, i) => {
      if (t.overflowsViewport) {
        findings.push(`FAIL ${where} 表 #${i + 1} が画面外へはみ出している（スクロール容器が無い）`);
      }
      if (!t.wrapped) findings.push(`WARN ${where} 表 #${i + 1} に .table-wrap が無い`);
    });
    const pale = await page.evaluate(faint, CONTRAST_MIN);
    new Map(pale.map((f) => [f.text, f])).forEach((f) => findings.push(`FAIL ${where} 字「${f.text}」${f.k ? `の色が背景に近い（比 ${f.k}。${CONTRAST_MIN} 以上にする）` : 'の下が絵か色の移り変わりで、比を測れない'}`));
    consoleErrors.forEach((e) => findings.push(`WARN ${where} console: ${e.slice(0, 120)}`));

    // どの図も、ノートパソコンの 1 画面に全体が入り、縮めた後も箱の名前が読めること
    for (const note of v.name === 'desktop-light' ? NOTES : []) {
      await page.setViewportSize(note);
      for (const f of await page.evaluate(oneScreen)) {
        const at = `${file} [${note.width}×${note.height}] 図「${f.label}」`;
        const px = Math.round(f.name * f.k * 10) / 10;
        const min = f.small && f.own && SMALL_OK[f.small]?.[0];
        if (f.small && !min) findings.push(`FAIL ${at}は下限の例外を名乗るが、例外の一覧（small-ok.json）に無い（${f.small}）`);
        if (f.name && !f.bold.includes(f.name)) findings.push(`FAIL ${at}の data-name=${f.name} の太字が図に無い。図は tools/visual の道具で作る`);
        if (f.name && f.names.length && Math.min(...f.names) !== f.name) findings.push(`FAIL ${at}の data-name=${f.name} が違う（一番小さい箱の名前は ${Math.min(...f.names)}px）`);
        if (note.width > PAPER && f.long && f.width <= 1084 && note.height - f.height > 12) findings.push(`FAIL ${at}が広い画面でも本文の幅のまま（${f.width}px）`);
        if (f.name && !f.names.length) findings.push(`FAIL ${at}に箱の名前の印（class="nm"）が無い。図は tools/visual の道具で作る`);
        if (f.least < TEXT_MIN) findings.push(`FAIL ${at}に ${TEXT_MIN}px より小さい字がある（${f.least}px）`);
        if (f.height > note.height) findings.push(`FAIL ${at}が 1 画面に入らない（上の帯を含めて ${f.height}px）`);
        if (!f.name) findings.push(`FAIL ${at}に箱の名前の大きさ（data-name）が無い。図は tools/visual の道具で作る`);
        else if (px < (min || NAME_MIN)) findings.push(`FAIL ${at}の箱の名前が ${px}px（下限 ${min || NAME_MIN}px）。横長に組み直す`);
        else if (px < NAME_MIN) findings.push(`WARN ${at}の箱の名前が ${px}px（下限の例外）`);
      }
      const paper = await page.evaluate(() => Math.round(document.querySelector('.wrap')?.getBoundingClientRect().width ?? 0));
      if (paper && note.width > PAPER && Math.abs(paper - paperAt(note.width)) > 1) findings.push(`FAIL ${file} [${note.width}×${note.height}] 白い紙の幅が ${paper}px（ほかの頁は ${paperAt(note.width)}px）`);
      const text = await page.evaluate(textWidth);
      if (text > TEXT_WIDTH) findings.push(`FAIL ${file} [${note.width}×${note.height}] 文章の幅が ${text}px（${TEXT_WIDTH}px まで。広げるのは横長の図だけ）`);
      // 倍率を上げると、表示域はその分狭く低くなる
      for (const z of SCALES) {
        await page.setViewportSize({ width: Math.floor(note.width / z), height: Math.floor(note.height / z) });
        for (const f of await page.evaluate(oneScreen)) {
          if (f.k < f.full * 0.99) findings.push(`FAIL ${file} [${note.width}×${note.height}・倍率 ${z * 100}%] 図「${f.label}」の字が大きくならない（14px の字が ${(14 * f.k * z).toFixed(1)}px。縮めなければ ${(14 * f.full * z).toFixed(1)}px）`);
        }
      }
    }
    if (v.name === 'desktop-light') (await page.evaluate(outside)).forEach((n) => findings.push(`FAIL ${file} 図「${n}」が図の枠（.fig）の外にある`));

    // 「拡大」で開いた図は、頁の中より大きく、狭い画面でも読め、縮めれば全体が見えること
    for (const size of v.name === 'desktop-light' ? ZOOMED : []) {
      await page.setViewportSize(size);
      for (const f of await page.evaluate(openZoom)) {
        const at = `${file} [${size.width}×${size.height}] 図「${f.label}」`;
        const px = (k) => `${(f.least * k).toFixed(1)}px`;
        const want = Math.max(f.page, f.room / ZOOM_BASE, ZOOM_TEXT / f.least);
        if (!f.first) findings.push(`FAIL ${at}が「拡大」で開かない`);
        else if (f.first < want * 0.99) findings.push(`FAIL ${at}の「拡大」の初めの字が小さい（一番小さい字が ${px(f.first)}。${px(want)} 以上にする）`);
        if (f.max < Math.max(want, ZOOM_MAX * f.room / ZOOM_BASE) * 0.99) findings.push(`FAIL ${at}の「拡大」の最大の字が小さい（一番小さい字が ${px(f.max)}）`);
        if (f.min > f.room + 1) findings.push(`FAIL ${at}が「縮小」を押し切っても画面の幅に入らない（${Math.round(f.min)}px）`);
      }
    }

    // 「拡大」のボタンは、どの幅でも図の字を隠さないこと
    for (const width of v.name === 'desktop-light' ? ZOOM_WIDTHS : []) {
      await page.setViewportSize({ width, height: v.height });
      for (const n of await page.evaluate(underZoom)) findings.push(`FAIL ${where} 幅 ${width}px で「拡大」のボタンが図の字に重なる（${n}）`);
    }

    await ctx.close();
  }
}
await browser.close();

const fails = findings.filter((f) => f.startsWith('FAIL'));
const warns = findings.filter((f) => f.startsWith('WARN'));

writeFileSync(join(outDir, 'report.json'),
  JSON.stringify({ htmlDir, files, views: VIEWS.map((v) => v.name), shots, findings }, null, 2));

console.log(`視覚確認 — ${files.length} ページ × ${VIEWS.length} 表示 = ${shots.length} 枚`);
console.log(`  出力: ${outDir}`);
findings.forEach((f) => console.log(`  ${f}`));
console.log(`  致命 ${fails.length} 件 / 警告 ${warns.length} 件`);
console.log(fails.length ? '視覚確認 FAIL' : '視覚確認 PASS');
process.exit(fails.length ? 1 : 0);
