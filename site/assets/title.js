/* The title on the front page is played like a loud signal: bom bom bom bom, dam dam.
   Each hit pushes the letters into a ceiling. Their ends flatten there, tear sideways and break up, then heal.
   At rest the page shows its normal text; a canvas takes over only while something moves. No sound is involved. */
{
// Archivo 900, width 125, as outlines in thousandths of an em (SIL Open Font License, see archivo-OFL.txt)
const GLYPHS = {"C":[[487,-12,429,-10,376,-6,327,3,281,14,240,28,203,46,170,67,140,91,115,118,94,148,76,181,62,217,53,256,47,299,45,344,50,409,63,468,86,521,117,567,158,608,207,641,265,667,331,685,406,696,489,700,536,699,580,694,623,686,662,676,700,662,735,646,766,628,795,607,820,584,842,558,861,531,875,502,886,471,892,439,894,405,654,405,653,419,651,433,646,445,641,457,633,469,624,480,613,489,602,498,589,506,574,513,558,519,542,523,524,526,505,528,485,529,460,528,437,525,416,521,397,514,380,506,364,496,350,485,338,473,327,459,318,444,311,428,306,411,302,394,300,376,299,357,299,332,300,314,302,296,306,279,311,263,318,246,327,231,337,217,349,205,363,193,378,183,395,174,414,168,434,163,456,160,480,159,502,160,523,161,542,164,561,169,578,174,593,180,607,188,619,196,630,206,640,216,647,227,653,239,658,252,660,265,661,279,894,279,892,246,886,215,877,185,863,156,846,129,824,104,800,81,772,60,741,42,706,26,668,12,627,1,583,-6,537,-11]],"L":[[74,0,74,688,321,688,321,189,767,189,767,0]],"I":[[74,0,74,688,321,688,321,0]],"P":[[74,0,74,688,627,688,654,687,679,683,703,677,726,668,747,658,767,644,785,629,801,612,815,593,828,572,838,550,847,526,852,501,856,475,857,447,856,419,852,391,846,366,838,342,828,319,815,298,800,279,784,262,766,247,746,234,725,223,702,215,678,209,653,205,627,204,321,204,321,0],[321,375,558,375,573,376,585,378,597,382,607,387,615,393,621,401,626,410,630,421,632,433,633,446,633,455,632,464,630,472,628,479,624,486,621,491,616,497,611,501,606,506,599,509,593,512,585,514,577,516,568,517,558,517,321,517]],"T":[[315,0,315,499,23,499,23,688,854,688,854,499,562,499,562,0]],"H":[[74,0,74,688,321,688,321,444,688,444,688,688,935,688,935,0,688,0,688,255,321,255,321,0]],"E":[[74,0,74,688,809,688,809,517,322,517,322,428,742,428,742,266,322,266,322,171,817,171,817,0]],"S":[[468,-12,433,-12,399,-10,366,-8,333,-5,302,-2,272,3,243,9,216,16,191,25,167,34,145,46,125,58,106,72,90,88,76,106,64,125,55,146,48,169,44,193,43,220,43,221,43,222,43,223,43,224,43,226,43,227,43,228,43,230,44,231,44,233,285,233,285,231,284,230,284,228,284,227,284,226,284,224,284,223,284,221,284,220,284,219,285,208,287,197,291,188,297,180,304,173,313,167,323,162,334,158,346,154,360,152,375,150,391,148,407,147,425,146,443,146,451,146,458,146,466,146,474,146,482,146,491,147,499,147,507,148,515,149,522,150,530,151,537,152,544,153,551,155,558,157,563,159,569,162,574,164,578,167,582,170,586,174,589,178,590,182,592,187,592,192,591,199,588,205,584,211,578,216,570,220,560,224,549,227,537,230,523,233,508,236,493,238,476,240,459,242,441,244,422,246,403,248,384,250,364,253,344,256,324,259,304,262,284,266,264,271,245,276,226,282,207,288,189,295,172,303,155,311,140,321,125,332,111,343,99,356,88,370,78,385,70,401,64,419,60,438,57,458,56,480,57,503,61,525,67,546,76,564,88,582,101,598,116,613,133,627,152,639,173,650,195,660,219,669,244,676,270,683,297,688,325,692,354,696,383,698,413,700,443,700,474,700,504,698,533,696,562,693,590,688,616,683,642,677,666,670,689,661,710,652,731,641,749,630,765,616,780,602,793,586,804,570,812,551,818,532,822,510,823,488,823,476,584,476,584,480,583,488,582,495,579,502,576,509,571,516,565,521,558,527,550,532,540,536,529,540,517,544,503,547,488,548,471,550,453,550,434,550,417,549,401,548,386,546,373,544,361,541,350,538,341,535,332,532,326,528,320,523,316,519,312,514,311,510,310,505,311,498,314,492,318,486,324,481,332,477,342,473,353,470,365,467,379,464,394,462,409,459,426,457,443,455,461,453,480,451,499,449,518,447,538,444,558,441,578,438,598,435,618,432,638,427,657,423,676,418,695,412,713,405,730,398,747,389,762,380,777,370,791,359,803,347,814,333,824,319,832,304,838,287,842,268,845,249,846,228,844,195,838,165,828,138,814,112,796,90,775,70,751,52,724,37,694,23,662,12,626,4,590,-3,551,-8,510,-11]],"Y":[[360,0,360,271,17,688,306,688,485,456,492,456,671,688,949,688,607,271,607,0]],"M":[[74,0,74,688,462,688,547,436,550,427,553,418,557,408,560,398,563,388,566,377,569,365,572,354,575,344,578,332,581,322,584,312,587,302,589,293,591,285,598,285,600,293,602,301,605,310,608,320,610,330,614,341,617,351,620,362,623,373,626,384,630,396,633,406,637,417,640,427,643,436,728,688,1104,688,1104,0,857,0,857,300,857,310,857,321,857,332,857,343,858,355,858,367,858,379,858,391,859,402,859,414,859,425,860,436,860,446,860,455,860,464,852,464,849,455,846,444,843,434,839,422,836,410,832,398,828,386,824,374,820,362,816,350,813,339,809,328,806,318,802,309,799,300,691,0,472,0,364,300,360,313,355,326,351,338,347,351,342,364,338,376,334,388,331,400,327,411,324,422,321,432,318,441,315,450,313,457,311,464,303,464,303,457,304,450,304,441,304,432,304,422,305,411,305,400,305,388,305,376,306,364,306,351,306,338,306,326,306,313,306,300,306,0]]};

const title = document.querySelector('.title');
const calm = matchMedia('(prefers-reduced-motion: reduce)');
if (title && !calm.matches) document.fonts.load('900 16px Archivo').then(faces => {
  if (!faces.length) return;
  const HALF = .3, BASE = .334;                 // half the height of a line, and how far the baseline sits below its middle
  const noise = (...n) => { let h = 2166136261; for (const v of n) { h ^= v + 1013; h = Math.imul(h, 16777619); h ^= h >>> 13; } return (Math.imul(h, 2654435761) >>> 8 & 0xffff) / 65536; };

  const shapes = {};
  for (const [c, list] of Object.entries(GLYPHS)) shapes[c] = list.map(flat => {
    const p = []; for (let i = 0; i < flat.length; i += 2) p.push([flat[i] / 1000, flat[i + 1] / 1000 - BASE]);
    return p;
  });

  const canvas = document.createElement('canvas'), g = canvas.getContext('2d');
  const sheet = document.createElement('canvas'), ink = sheet.getContext('2d');   // every letter drawn once; a hit only copies strips from it
  const EDGE = .14, TALL = .38, FINE = 1.3;            // room beside and above a letter on the sheet, and its extra height in pixels
  canvas.setAttribute('aria-hidden', 'true'); title.append(canvas);
  let letters = [], scale = 1, left = 0, top = 0;
  const measure = () => {
    const box = title.getBoundingClientRect(), r = document.createRange();
    letters = [...title.querySelectorAll('b')].flatMap((line, row) => {
      const em = parseFloat(getComputedStyle(line).fontSize), text = line.firstChild, b = line.parentElement.getBoundingClientRect();
      return [...text.data].map((c, i) => {
        r.setStart(text, i); r.setEnd(text, i + 1); const q = r.getBoundingClientRect();
        return {c, row, em, x: q.left - box.left, w: q.width, y: (b.top + b.bottom) / 2 - box.top, side: (q.left + q.width / 2 - box.left) / box.width * 2 - 1};
      }).filter(l => l.c !== ' ');
    });
    left = Math.min(box.left, 56); top = Math.ceil(letters[0].em * .08);
    const w = box.width + left * 2, h = box.height + top * 2;
    scale = Math.min(devicePixelRatio || 1, 2, 4096 / w);
    canvas.width = Math.round(w * scale); canvas.height = Math.round(h * scale);
    canvas.style.cssText = `left:${-left}px;top:${-top}px;width:${w}px;height:${h}px`;
    const next = [0, 0], row = Math.ceil(Math.max(...letters.map(l => l.em)) * scale * TALL * 2 * FINE) + 4;
    for (const l of letters) { const px = l.em * scale; l.edge = Math.round(EDGE * px); l.cell = Math.ceil(l.w * scale) + l.edge * 2; l.sx = next[l.row]; l.sy = l.row * row + Math.round(TALL * px * FINE) + 2; next[l.row] += l.cell + 2; }
    sheet.width = Math.max(...next); sheet.height = row * 2; ink.fillStyle = getComputedStyle(title).color;
    for (const l of letters) {
      const px = l.em * scale, path = new Path2D();
      for (const shape of shapes[l.c]) { shape.forEach(([x, y], i) => i ? path.lineTo(x, -y) : path.moveTo(x, -y)); path.closePath(); }
      ink.setTransform(px, 0, 0, px * FINE, l.sx + l.edge, l.sy); ink.fill(path);
    }
  };

  /* One letter. k is how hard it is hit: 0 at rest, about 1 on a full hit. */
  const draw = (l, id, k, grain) => {
    const px = l.em * scale, hit = Math.min(1, k), d = Math.min(1.15, k), P = v => Math.round(v * px);
    const up = P(HALF + (l.row ? .014 : .05) * hit), down = P(HALF + (l.row ? .05 : .014) * hit);   // the ceilings give a little
    const gain = 1 + .3 * hit;                         // turned up, so more of the letter lies beyond the ceiling and is cut off
    const ox = Math.round((l.x + left + l.side * .045 * hit * l.em) * scale), oy = Math.round((l.y + top) * scale);
    const end = l.w / l.em + EDGE, rnd = (...n) => noise(id, grain, ...n), far = (n, v) => P((rnd(n, 3) - .5) * v * d);
    const copy = (x0, x1, y0, y1, shift = 0) => {      // whole pixels, measured from the letter's left edge and middle
      x0 = Math.max(x0, -l.edge); x1 = Math.min(x1, l.cell - l.edge);
      if (x1 > x0 && y1 > y0) g.drawImage(sheet, l.sx + l.edge + x0, l.sy + y0 / gain * FINE, x1 - x0, (y1 - y0) / gain * FINE, ox + x0 + shift, oy + y0, x1 - x0, y1 - y0);
    };
    if (hit < .03) return copy(-l.edge, l.cell, -up, down);
    const deep = P(.17), thick = P(.03);
    for (const s of [-1, 1]) {                         // -1 the top end, 1 the bottom end; v is measured inwards from the ceiling
      const c = s < 0 ? up : down, b = s < 0 ? 10 : 20, slide = far(b, .1);
      const bit = (x0, x1, v0, v1, shift) => s < 0 ? copy(P(x0), P(x1), v0 - c, v1 - c, shift) : copy(P(x0), P(x1), c - v1, c - v0, shift);
      // the clipped line: what hit the ceiling, flat and torn into long and short pieces
      for (let x = -EDGE - rnd(b, 9) * .1, n = 0; x < end; n++) {
        const a = rnd(b, n, 1), q = rnd(b, n, 2), solid = .016 + a * a * .24;
        bit(x, x + solid, 0, thick, slide); x += solid + (.012 + q * q * .11) * d;
      }
      // under it the letter ends like a loud waveform: thin bars of uneven height, some of them missing
      for (let x = -EDGE, n = 0; x < end; n++) {
        const w = .012 + rnd(b, n, 4) * .03, q = rnd(b, n, 5), gone = rnd(b, n, 6) > .86;
        bit(x, x + w, Math.min(deep, thick + P((.02 + (gone ? .1 : Math.pow(q, 2.4) * .11)) * d)), deep); x += w;
      }
    }
    // the middle stays whole so the word can be read; a hard hit tears one strip of it sideways
    const y0 = deep - up, y1 = down - deep, torn = hit > .55 && rnd(7) > .35, y = Math.round(y0 + (y1 - y0) * (.1 + rnd(8) * .6)), h = torn ? P(.045) : 0;
    copy(-l.edge, l.cell, y0, y); copy(-l.edge, l.cell, y, y + h, far(30, .2)); copy(-l.edge, l.cell, y + h, y1);
  };

  /* The beat. Times in ms: [start, kind, strength of the upper line, strength of the lower line] */
  const BEAT = 430, bar = at => [
    ...[0, 1, 2, 3].map(i => [at + i * BEAT, 'bom', i % 2 ? .92 : 1, i % 2 ? 1 : .92]),
    [at + 4 * BEAT, 'dam', 1.15, .5], [at + 4.5 * BEAT, 'dam', .5, 1.15]];
  const SHAPE = {bom: [26, 105, 200], dam: [16, 70, 125]};   // rise, hold against the ceiling, fall
  const level = (t, kind) => {
    const [rise, hold, fall] = SHAPE[kind];
    if (t < 0) return 0; if (t < rise) return t / rise; t -= rise;
    if (t < hold) return 1 - .08 * t / hold; t -= hold;
    return t < fall ? .92 * Math.pow(1 - t / fall, 1.7) : 0;
  };

  let hits = [], start = null, raf = 0;
  const frame = now => {
    start ??= now; const t = now - start;
    hits = hits.filter(h => t < h.at + 480);
    if (!hits.length || busy()) { raf = 0; start = null; title.classList.remove('hit'); g.clearRect(0, 0, canvas.width, canvas.height); return; }
    g.clearRect(0, 0, canvas.width, canvas.height);
    letters.forEach((l, i) => {
      let k = 0, grain = 0;
      for (const h of hits) if (h.only === undefined || h.only === i) {
        const v = level(t - h.at, h.kind) * (l.row ? h.low : h.high) * (.86 + .2 * noise(i, h.n));
        if (v > k) { k = v; grain = h.n * 2 + (t - h.at > SHAPE[h.kind][0] + SHAPE[h.kind][1]); }   // one break-up for the blow, one for the fall: no fast flicker
      }
      draw(l, i, k, grain);
    });
    title.classList.add('hit'); raf = requestAnimationFrame(frame);
  };
  const busy = () => document.documentElement.classList.contains('playing');   // the demo moves the title in its own way
  const play = list => {
    if (raf || busy() || document.hidden) return; measure();
    hits = list.map((h, n) => ({n, ...h})); raf = requestAnimationFrame(frame);
  };
  const beat = (bars = 1) => play(Array.from({length: bars}, (_, i) => bar(120 + i * 6 * BEAT)).flat().map(([at, kind, high, low]) => ({at, kind, high, low})));

  const first = () => { if (document.hidden) return; document.removeEventListener('visibilitychange', first); beat(2); };
  document.addEventListener('visibilitychange', first); first();
  title.addEventListener('click', () => beat());
  let over = -1;                                       // a mouse hits the single letter it touches
  title.addEventListener('pointermove', ev => {
    if (ev.pointerType !== 'mouse' || raf) return;
    if (!letters.length) measure();
    const box = title.getBoundingClientRect(), x = ev.clientX - box.left, y = ev.clientY - box.top;
    const i = letters.findIndex(l => x >= l.x && x < l.x + l.w && Math.abs(y - l.y) < l.em * HALF);
    if (i !== over && (over = i) >= 0) play([{at: 0, kind: 'bom', high: 1, low: 1, only: i}]);
  });
  title.addEventListener('pointerleave', () => over = -1);
  addEventListener('resize', () => { letters = []; if (raf) measure(); });
  let away = false;                                    // once more whenever the title scrolls back into view
  new IntersectionObserver(([en]) => { if (!en.isIntersecting) away = true; else if (away && en.intersectionRatio > .6) { away = false; beat(); } }, {threshold: [0, .65]}).observe(title);
}).catch(() => {});
}
