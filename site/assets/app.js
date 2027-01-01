{
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const root = document.documentElement; root.classList.add('js');
const assets = new URL('.', document.currentScript.src);

/* ---- which computer is this? ---- */
const ua = navigator.userAgent, NAMES = {mac: 'macOS', win: 'Windows', linux: 'Linux'};
const phone = /Android|iPhone|iPad|iPod|Mobile/i.test(ua) || (/Mac/.test(ua) && navigator.maxTouchPoints > 1);
const os = phone ? null : /Windows/.test(ua) ? 'win' : /Mac/.test(ua) ? 'mac' : /Linux|X11/.test(ua) && !/CrOS/.test(ua) ? 'linux' : null;

const copy = async text => {
  try { await navigator.clipboard.writeText(text); return true; } catch { return false; }
};

const size = n => (n / 1048576).toFixed(1) + ' MB';
const make = (tag, props) => Object.assign(document.createElement(tag), props);

/* ---- the big button on a plugin's own page ---- */
const top_ = $('[data-page]'), main = $('[data-main]');
const mainButton = () => {
  if (!main) return;
  const note = $('[data-getnote]'), name = $('h1').textContent, file = os && $(`#download [data-os="${os}"]`);
  if (file) {
    main.href = $('a', file).href; main.textContent = `Download for ${NAMES[os]}`;
    note.replaceChildren($('[data-size]', file).parentElement.textContent + '. ', make('a', {href: 'install/', textContent: 'How to install'}));
  } else if (phone) {
    main.textContent = 'Send this link to your computer';
    note.textContent = `${name} runs on computers, not on phones or tablets.`;
    main.onclick = async ev => {
      ev.preventDefault(); const url = location.href.split('#')[0];
      if (navigator.share) { try { await navigator.share({title: document.title, url}); } catch {} }
      else note.textContent = await copy(url) ? 'Link copied. Paste it into a message to yourself.' : url;
    };
  } else if (os) note.textContent = `There is no ${NAMES[os]} version yet.`;
};
mainButton();

/* ---- catalog cards ---- */
const cards = $$('[data-card]');
const standing = c => {
  const has = Object.keys(NAMES).filter(k => c.dataset[k]), shaky = c.dataset.shaky.split(' ');
  const say = (word, ks) => ks.length ? `${word} ${ks.map(k => NAMES[k]).join(', ').replace(/, ([^,]*)$/, ' and $1')}.` : '';
  return [say('Ready for', has.filter(k => !shaky.includes(k))), say('Experimental on', has.filter(k => shaky.includes(k)))].filter(Boolean).join(' ');
};
const dress = c => {
  const has = Object.keys(NAMES).filter(k => c.dataset[k]), go = $('[data-go]', c); if (!go) return;
  if (os && c.dataset[os]) { go.href = c.dataset[os]; go.textContent = `Download for ${NAMES[os]}`; }
  else if (phone) go.textContent = 'See details';
  else if (os && has.length) { go.textContent = 'See details'; $('[data-state]', c).textContent = `${standing(c)} No ${NAMES[os]} version yet.`; }
};
cards.forEach(dress);

const bar = $('.filters');
if (bar) {
  const want = {kind: '', ready: false, text: ''}, find = $('[data-find]'), none = $('[data-none]');
  const list = $$('[data-card]', bar.parentElement), more = $('.card.more', bar.parentElement);
  const filter = () => {
    let n = 0;
    for (const c of list) {
      const show = (!want.kind || c.dataset.kind === want.kind) && (!want.ready || c.dataset.ready === '1') && c.textContent.toLowerCase().includes(want.text);
      c.hidden = !show; n += show;
    }
    more.hidden = Boolean(want.kind || want.ready || want.text);
    none.textContent = n ? '' : 'Nothing matches that yet.';
  };
  bar.hidden = false;
  $$('[data-kindis]', bar).forEach(b => b.onclick = () => { want.kind = b.dataset.kindis; $$('[data-kindis]', bar).forEach(x => x.setAttribute('aria-pressed', x === b)); filter(); });
  const only = $('[data-readyonly]', bar); only.onclick = () => { want.ready = !want.ready; only.setAttribute('aria-pressed', want.ready); filter(); };
  if (find) find.oninput = () => { want.text = find.value.trim().toLowerCase(); filter(); };
  bar.refilter = filter;
}

/* ---- newer releases: the page already has working links, this only refreshes them ---- */
const kinds = [['mac', /mac|osx|darwin/i], ['win', /win/i], ['linux', /linux/i]];
const latest = async repo => {
  const key = 'rel4-' + repo;
  try { const c = JSON.parse(localStorage.getItem(key)); if (c && Date.now() - c.t < 18e5) return c.r; } catch {}
  const res = await fetch(`https://api.github.com/repos/${repo}/releases?per_page=10`);
  if (!res.ok) return null;
  const rel = (await res.json()).find(r => !r.draft && !r.prerelease), files = {};
  const byHand = a => !/\.(pkg|exe|msi)$/i.test(a.name);   // an installer is easier than an archive
  for (const a of [...(rel?.assets ?? [])].sort((a, b) => byHand(a) - byHand(b))) {
    if (!/\.(zip|dmg|pkg|exe|msi|tar\.gz|tgz)$/i.test(a.name) || !a.browser_download_url.startsWith(`https://github.com/${repo}/`)) continue;
    const k = kinds.find(([, re]) => re.test(a.name))?.[0];
    if (k && !files[k]) files[k] = {url: a.browser_download_url, size: a.size, hash: (a.digest || '').replace('sha256:', '')};
  }
  const r = Object.keys(files).length ? {v: rel.tag_name.replace(/^v/, ''), files} : null;
  try { localStorage.setItem(key, JSON.stringify({t: Date.now(), r})); } catch {}
  return r;
};
const updateCard = (c, r) => {
  for (const k in r.files) c.dataset[k] = r.files[k].url;
  c.dataset.ready = '1';
  const state = $('[data-state]', c); state.classList.remove('soon');
  state.textContent = standing(c);
  if (!$('[data-go]', c)) { const a = make('a', {className: 'btn', href: $('h3 a', c).href + '#download', textContent: 'Get ' + $('h3', c).textContent}); a.dataset.go = ''; $('.do', c).append(a); }
  dress(c);
};
const updatePage = r => {
  const old = $('[data-version]');
  $$('[data-soon]').forEach((box, i) => {
    if (i < $$('[data-soon]').length - 1) return box.replaceWith(make('a', {className: 'btn', href: '#download', textContent: 'Go to the download'}));
    box.replaceChildren(make('p', {className: 'meta', textContent: 'Version ' + r.v}), ...Object.entries(r.files).map(([k, f]) => {
      const a = make('a', {className: 'btn', href: f.url, textContent: `Download for ${NAMES[k]} (${size(f.size)})`}); a.style.cssText = 'width:100%;margin-top:10px'; return a;
    }));
    const how = $('[data-howto]'); if (how) how.hidden = false;
  });
  const was = old?.textContent; if (old) old.textContent = 'Version ' + r.v;
  $$('[data-files] [data-os]').forEach(el => {
    const f = r.files[el.dataset.os], n = $('[data-size]', el);
    if (f) { $('a', el).href = f.url; n.textContent = size(f.size); }
    else if (was && was !== 'Version ' + r.v) n.textContent += `, ${was.toLowerCase()}`;
  });
  for (const [k, f] of Object.entries(r.files)) $$(`[data-hash="${k}"]`).forEach(el => {
    f.hash ? el.replaceChildren(`For version ${r.v} the result must be `, make('code', {className: 'p', textContent: f.hash})) : el.replaceChildren('Compare the result with the release page.');
    const line = $('code', el.previousElementSibling), file = f.url.split('/').pop();
    line.textContent = {mac: `shasum -a 256 ${file}`, win: `certutil -hashfile ${file} SHA256`, linux: `sha256sum ${file}`}[k];
  });
  mainButton();
};
/* GitHub allows 60 questions an hour without an account, so a page asks about ten plugins at most: its own, then the unreleased ones. */
const refresh = async () => {
  const todo = new Map();
  if (top_) todo.set(top_.dataset.repo, true);
  for (const c of [...cards].sort((a, b) => a.dataset.ready - b.dataset.ready)) if (todo.size < 10) todo.set(c.dataset.repo, true);
  await Promise.all([...todo.keys()].map(async repo => {
    const r = await latest(repo).catch(() => null); if (!r) return;
    if (top_?.dataset.repo === repo) updatePage(r);
    cards.filter(c => c.dataset.repo === repo).forEach(c => {
      const fresh = c.dataset.ready === '0'; updateCard(c, r);
      if (fresh && $(`[data-sw="${c.dataset.card}"]`)) $$('[data-unreleased]').forEach(el => el.hidden = true);
    });
  }));
  bar?.refilter();
};
refresh();

/* ---- install guide ---- */
const tabs = $$('[role=tab]');
if (tabs.length) {
  const pick = (k, focus) => tabs.forEach(t => {
    const on = t.getAttribute('aria-controls') === k;
    t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; if (on && focus) t.focus();
    document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
  });
  tabs[0].parentElement.hidden = false;
  tabs.forEach((t, i) => {
    t.onclick = () => pick(t.getAttribute('aria-controls'));
    t.onkeydown = e => { const d = {ArrowRight: 1, ArrowLeft: -1}[e.key]; if (d) pick(tabs[(i + d + tabs.length) % tabs.length].getAttribute('aria-controls'), true); };
  });
  pick(NAMES[location.hash.slice(1)] ? location.hash.slice(1) : os || 'mac');
}
$$('[data-copy]').forEach(b => b.onclick = async () => {
  const code = b.previousElementSibling;
  if (await copy(code.textContent)) b.textContent = 'Copied';
  else { getSelection().selectAllChildren(code); b.textContent = 'Selected'; }
  setTimeout(() => b.textContent = 'Copy', 1800);
});

/* ---- the riff ---- */
const canvas = $('[data-wave]');
if (canvas) {
  const still = matchMedia('(prefers-reduced-motion: reduce)'), letters = $$('.title b'), msg = $('[data-msg]');
  let meta, ctx, gains, analyser, started = 0, playing = false, busy = false, raf = 0;
  const on = {ejder: false, terazi: false};
  const version = () => on.ejder ? (on.terazi ? 'both' : 'ejder') : on.terazi ? 'terazi' : 'synth';
  const position = () => playing ? ((ctx.currentTime - started) % meta.loop + meta.loop) % meta.loop / meta.loop : 0;

  const draw = () => {
    if (!meta) return;
    const w = canvas.clientWidth, h = canvas.clientHeight, d = Math.min(devicePixelRatio || 1, 2);
    if (canvas.width !== Math.round(w * d)) canvas.width = Math.round(w * d);
    if (canvas.height !== Math.round(h * d)) canvas.height = Math.round(h * d);
    const g = canvas.getContext('2d'); g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h);
    const p = meta.peaks[version()], n = Math.floor(w / 5), top = h / 2 - 3, now = position() * n;
    for (let i = 0; i < n; i++) {
      const part = p.slice(Math.floor(i * p.length / n), Math.max(Math.floor(i * p.length / n) + 1, Math.floor((i + 1) * p.length / n)));
      const m = part.reduce((x, y) => x + y, 0) / part.length;
      const y = Math.max(2, Math.min(top, m * h * .95));
      g.fillStyle = playing && i <= now ? '#f3f3f1' : '#ff3a1d'; g.fillRect(i * 5, h / 2 - y, 4, y * 2);
    }
    g.fillStyle = '#f3f3f1'; g.fillRect(0, 0, w, 2); g.fillRect(0, h - 2, w, 2);
  };
  const frame = () => {
    draw();
    if (!still.matches) {
      const b = new Uint8Array(analyser.fftSize); analyser.getByteTimeDomainData(b);
      let m = 0; for (const v of b) m = Math.max(m, Math.abs(v - 128) / 128);
      letters.forEach(l => l.style.transform = `scaleY(${(1 + m * (on.ejder ? .75 : .4)).toFixed(3)})`);
    }
    raf = requestAnimationFrame(frame);
  };
  const load = async () => {
    const AC = window.AudioContext || window.webkitAudioContext; ctx ??= new AC(); ctx.resume();
    if (gains) return;
    const names = ['synth', 'ejder', 'terazi', 'both'];
    const bufs = await Promise.all(names.map(async n => {
      const r = await fetch(new URL(`audio/${n}.mp3`, assets)); if (!r.ok) throw Error(r.status);
      const data = await r.arrayBuffer(); return new Promise((ok, no) => ctx.decodeAudioData(data, ok, no));
    }));
    analyser = ctx.createAnalyser(); analyser.fftSize = 1024; analyser.connect(ctx.destination);
    gains = {bufs, names};
  };
  let sources = [], nodes = {};
  const mix = t => gains.names.forEach(n => nodes[n].gain.setTargetAtTime(n === version() ? 1 : 0, ctx.currentTime, t));
  const ui = () => {
    root.classList.toggle('playing', playing); root.classList.toggle('loading', busy); root.classList.toggle('burnt', playing && on.ejder);
    $$('button.play').forEach(b => b.setAttribute('aria-label', playing ? 'Stop the demo' : 'Play the demo'));
    $$('[data-playtext]').forEach(e => e.textContent = busy ? 'Loading the demo' : playing ? 'Stop the demo' : 'Play the demo');
    for (const k in on) { $(`[data-sw=${k}]`).setAttribute('aria-checked', on[k]); $(`[data-sw=${k}] [data-state]`).textContent = on[k] ? 'on' : 'off'; $(`[data-unit=${k}]`).classList.toggle('out', !on[k]); }
    draw();
  };
  const stop = () => { sources.forEach(s => s.stop()); sources = []; playing = false; cancelAnimationFrame(raf); letters.forEach(l => l.style.transform = ''); ui(); };
  const toggle = async () => {
    if (busy) return; if (playing) return stop();
    busy = true; msg.textContent = ''; ui();
    try {
      await load(); const t = ctx.currentTime + .06;
      gains.names.forEach((n, i) => {
        const s = ctx.createBufferSource(), g = nodes[n] = ctx.createGain(); g.gain.value = n === version() ? 1 : 0;
        s.buffer = gains.bufs[i]; s.loop = true; s.loopStart = meta.pad; s.loopEnd = meta.pad + meta.loop;
        s.connect(g).connect(analyser); s.start(t, meta.pad); sources.push(s);
      });
      started = t; playing = true; raf = requestAnimationFrame(frame);
    } catch { msg.textContent = 'The sound could not load. Check your connection and press play again.'; }
    busy = false; ui();
  };
  $$('[data-play]').forEach(b => b.onclick = toggle);
  $$('[data-sw]').forEach(b => b.onclick = () => { on[b.dataset.sw] = !on[b.dataset.sw]; if (playing) mix(.012); ui(); });
  fetch(new URL('audio/riff.json', assets)).then(r => r.json()).then(j => { meta = j; draw(); }).catch(() => { msg.textContent = 'The sound could not load.'; });
  const ro = new ResizeObserver(draw); ro.observe(canvas);
}
}
