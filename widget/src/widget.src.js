// Word of the day from the "Kanji Cards" app: one of its 300 JLPT N5 words each day, in the order the app teaches them.
// The word list, sentences, kanji table and notes are plain text files in the repository, in widget/src.
// To stay under the size limit, build.py packs them here with deflate and writes the bytes as base64. unpack() is a small inflate.
const DATA = "@DATA@";
const unpack = text => {
  const A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", V = {}, src = [], out = [];
  for (let i = 0; i < 64; i++) V[A[i]] = i;
  for (let i = 0; i < text.length; i += 4) { const n = V[text[i]] << 18 | V[text[i + 1]] << 12 | (V[text[i + 2]] || 0) << 6 | (V[text[i + 3]] || 0); src.push(n >> 16, n >> 8 & 255, n & 255); }
  let at = 0, hold = 0, have = 0, last = 0;
  const bits = n => { while (have < n) { hold |= (src[at++] || 0) << have; have += 8; } const v = hold & (1 << n) - 1; hold >>>= n; have -= n; return v; };
  const tree = lens => { const count = Array(16).fill(0), next = [0, 0], sym = []; lens.forEach(l => { if (l) count[l]++; }); for (let i = 1; i < 15; i++) next[i + 1] = next[i] + count[i]; lens.forEach((l, i) => { if (l) sym[next[l]++] = i; }); return { count, sym }; };
  const read = t => { let code = 0, first = 0, index = 0; for (let l = 1; l < 16; l++) { code |= bits(1); const c = t.count[l]; if (code - c < first) return t.sym[index + code - first]; index += c; first = first + c << 1; code <<= 1; } return 256; };
  const steps = (n, base, per) => { const b = [], e = []; for (let i = 0, v = base; i < n; i++) { const x = i < per * 2 ? 0 : (i / per | 0) - 1; b.push(v); e.push(x); v += 1 << x; } return [b, e]; };
  const [lenBase, lenBits] = steps(28, 3, 4), [distBase, distBits] = steps(30, 1, 2);
  lenBase.push(258); lenBits.push(0);
  while (!last) {
    last = bits(1); bits(2);   // build.py writes only blocks with their own code tables
    const nl = bits(5) + 257, nd = bits(5) + 1, nc = bits(4) + 4, cl = Array(19).fill(0), lens = [];
    [16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15].slice(0, nc).forEach(i => { cl[i] = bits(3); });
    const ct = tree(cl);
    while (lens.length < nl + nd) { const s = read(ct); if (s < 16) lens.push(s); else { const v = s === 16 ? lens[lens.length - 1] : 0; for (let n = s === 16 ? 3 + bits(2) : s === 17 ? 3 + bits(3) : 11 + bits(7); n; n--) lens.push(v); } }
    const lt = tree(lens.slice(0, nl)), dt = tree(lens.slice(nl));
    for (let s = read(lt); s !== 256; s = read(lt)) {
      if (s < 256) { out.push(s); continue; }
      let n = lenBase[s - 257] + bits(lenBits[s - 257]); const d = read(dt), from = distBase[d] + bits(distBits[d]);
      while (n--) out.push(out[out.length - from]);
    }
  }
  let str = "";   // the bytes are UTF-8
  for (let i = 0; i < out.length;) { const c = out[i++]; str += String.fromCharCode(c < 128 ? c : c < 224 ? (c & 31) << 6 | out[i++] & 63 : (c & 15) << 12 | (out[i++] & 63) << 6 | out[i++] & 63); }
  return str;
};
const [WORDS, JA, ROMAJI, ENGLISH, KANJI, NOTES] = unpack(DATA).split("\n\n").map(part => part.split("\n"));
const NOTE = Object.fromEntries(NOTES.map(l => l.split("|")));
// a kanji: its meaning, its radical, its other parts, and another common reading. "*" stands for a kanji that is a radical itself
const PARTS = Object.fromEntries(KANJI.map(l => { const [k, m, radical, rest, also] = l.split("|"); return [k, { k, m: m[0].toUpperCase() + m.slice(1), radical, rest, also }]; }));
// a word: kana is empty if the word is kana. Three sentences each: Japanese, romaji, English
const ITEMS = WORDS.map((row, i) => { const [g, k, ro, pos, m] = row.split("|"); return { n: i + 1, g, k, ro, pos, m: m[0].toUpperCase() + m.slice(1), ex: [0, 1, 2].map(j => [JA, ROMAJI, ENGLISH].map(c => c[i * 3 + j])) }; });
// the app's painting for each word: paintings/words/001.jpg to 300.jpg in the repository, at a fixed commit
const N = ITEMS.length, pic = n => "https://raw.githubusercontent.com/duyenfine/kanji-flashcards/f084f97c531b392cffbeef670b1417a290a84ff6/paintings/words/" + String(n).padStart(3, "0") + ".jpg";

// from start.js, as they are
const DAY = 86400000;
const dayAt = (year, month, day) => Date.UTC(year, month - 1, day) / DAY;
const FORMATS = new Map(), formatOf = (locale, options) => { const key = locale + JSON.stringify(options); if (!FORMATS.has(key)) FORMATS.set(key, new Intl.DateTimeFormat(locale, options)); return FORMATS.get(key); };
const dayOf = (when, zone) => {
  if (typeof when === "string" && /^\d{4}-\d{2}-\d{2}([T ][\d:.]+)?$/.test(when)) return dayAt(+when.slice(0, 4), +when.slice(5, 7), +when.slice(8, 10));
  if (typeof when === "number" && Math.abs(when) < 1e7) return when;
  const date = new Date(typeof when === "number" && when >= 1e9 && when < 4e9 ? when * 1000 : when ?? NaN), p = {};
  if (isNaN(date)) return NaN;
  for (const { type, value } of formatOf("en-US", { timeZone: zone, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(date)) p[type] = +value;
  return dayAt(p.year, p.month, p.day);
};
const midnights = (now, n = 3) => Array.from({ length: n }, (_, i) => { const d = new Date(now); return { at: new Date(d.getFullYear(), d.getMonth(), d.getDate() + i + 1).getTime() + 1000, state: {} }; });
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o }), pill = (label, color, { icon, font = 15, ...o }) => HStack({ spacing: 6, clip: "capsule", ...o }, icon ? Icon(icon, { font: 17, weight: "semibold", color }) : null, t(label, font, "semibold", { color, padding: { trailing: icon ? 4 : 0 } }));
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    main: (label, action, args, o) => Button({ action, args, hidden: o?.hidden }, pill(label, ground, { height: 40, padding: { horizontal: 16 }, background: ink, ...o, hidden: undefined })),
    quiet: (label, action, args, o) => Button({ action, args, hidden: o?.hidden }, pill(label, ink, { height: 32, padding: { horizontal: 12 }, border: { color: { color: ink, opacity: 0.2 }, width: 1 }, ...o, hidden: undefined })),
    round: (icon, label, action, args, o) => Button({ action, args, hidden: o?.hidden }, Icon(icon, { label, font: 17, color: gray, width: 32, height: 32, ...o, hidden: undefined })),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };

const { ground, well, ink, gray, accent, muted, t, second, main, quiet, round, root } = system({ ground: { light: "#FEC4BE", dark: "#431614" }, well: { light: "#FFABA3", dark: "#572220" }, ink: { light: "#371210", dark: "#FFEDEB" }, gray: { light: "#371210BF", dark: "#FFEDEBB8" }, accent: { light: "#8A0314", dark: "#FFB0A9" }, muted: { light: "#371210B8", dark: "#FFEDEB9E" } });
const LEFT = { maxWidth: "infinity", frameAlign: "leading" }, out = (margin, button) => VStack({ margin }, button), LOW = { horizontal: -4, bottom: -4 };
const FIRST = dayAt(2026, 12, 30);   // the day that shows the first word
const itemAt = (ctx, k = 0) => ITEMS[(((dayOf(ctx.now, ctx.timeZone) - FIRST + (ctx.state.wordSkip || 0) + k) % N) + N) % N];
const kindOf = it => "N5 " + it.pos;
const short = it => it.m.split(/,| \(/)[0].replace("The day", "Day");
const cut = g => g.length < 6 ? [g] : g.startsWith("お願い") ? ["お願い", "します"] : [g.slice(0, g.length - 5), g.slice(-5)];   // the long phrases stand on two lines
const sizeFor = (rows, w, h) => [48, 34, 28, 20, 17, 13].find(s => s * Math.max(...rows.map(r => r.length)) <= w && s * 1.25 * rows.length <= h) || 13;

// the hanko seal that holds the word
const seal = (it, w, h, corner) => { const rows = cut(it.g); return ZStack({ width: w, height: h, accentable: true },
  RoundedRectangle({ radius: corner ? "concentric" : 9, fill: accent }),
  VStack({ spacing: 0 }, rows.map(r => Text(r, { font: sizeFor(rows, w - 12, h - 8), weight: "bold", color: ground, lineLimit: 1 })))); };
// meaning and reading beside the seal
const words = (it, clear = 0) => VStack({ align: "leading", spacing: 0, ...LEFT },
  second(kindOf(it), 15, { ...LEFT, padding: { trailing: clear } }),
  t(it.m, 17, "semibold", { lineLimit: 2, ...LEFT, padding: { top: 2 } }),
  t(it.k || it.ro, 15, "regular", { minScale: 0.87, ...LEFT, padding: { top: 6 } }),
  it.k ? Text(it.ro, { font: 13, color: muted, lineLimit: 1, minScale: 1, ...LEFT, padding: { top: 6 } }) : null);
// an example sentence: Japanese, romaji, English
const sentence = (e, n = 1) => VStack({ align: "leading", spacing: 4, ...LEFT },
  t(e[0], 15, "semibold", { lineLimit: n, ...LEFT }),
  Text(e[1], { font: 13, color: muted, lineLimit: n, ...LEFT }),
  second(e[2], 13, { lineLimit: n, ...LEFT }));
const painting = (it, w, h, r = 16) => Image(pic(it.n), { mode: "fill", width: w, height: h, cornerRadius: r, media: true, label: "Painting for " + it.g });
// the painting with the shorter sentence, or two sentences
const PIC = 128, BIG = 120;
const examples = (it, plain) => !plain
  ? HStack({ spacing: 12, align: "center", ...LEFT, height: PIC }, painting(it, PIC, PIC), sentence(it.ex.slice(0, 2).reduce((a, b) => b.join("").length < a.join("").length ? b : a), 3))
  : VStack({ align: "leading", spacing: 12, ...LEFT, height: PIC, frameAlign: "topLeading" }, it.ex.slice(0, 2).map(e => sentence(e)));
const nextBtn = big => big ? main("Next word", "next", undefined, { icon: "arrow-right", maxWidth: "infinity" }) : quiet("Next", "next", undefined, { icon: "arrow-right", maxWidth: "infinity" });
// the sound of a short reading in kana, with long vowels marked
const ROWS = { "": "アイウエオ", k: "カキクケコ", s: "サシスセソ", t: "タチツテト", n: "ナニヌネノ", h: "ハヒフヘホ", m: "マミムメモ", y: "ヤ_ユ_ヨ", r: "ラリルレロ", w: "ワ", g: "ガギグゲゴ", z: "ザジズゼゾ", d: "ダ__デド", b: "バビブベボ" }, SOUND = { ン: "n", シ: "shi", チ: "chi", ツ: "tsu", フ: "fu", ジ: "ji" };
Object.entries(ROWS).forEach(([c, r]) => [...r].forEach((x, i) => { SOUND[x] = SOUND[x] || c + "aiueo"[i]; }));
const sound = kana => [...kana].map(c => c < "ァ" ? String.fromCharCode(c.charCodeAt(0) + 96) : c).join("").replace(/([キシチニヒミリギジビ])([ャュョ])/g, (_, a, b) => "<" + SOUND[a].slice(0, -1) + (/sh|ch|j/.test(SOUND[a]) ? "" : "y") + "auo"["ャュョ".indexOf(b)] + ">").replace(/[ァ-ヺ]/g, c => SOUND[c] || c).replace(/[<>]/g, "").replace(/ou|oo/g, "ō").replace(/uu/g, "ū");
// what the word is made of: each kanji with its meaning, radical and other parts, or a note on a word in kana
const madeOf = it => {
  const ks = [...new Set(it.g)].filter(c => PARTS[c]).map(c => PARTS[c]), one = ks.length === 1, few = ks.length < 3;
  if (!ks.length) return Text(NOTE[it.g], { font: 15, color: ink, lineLimit: 6, ...LEFT });
  const line = (s, color, o) => Text(s, { font: 13, color, lineLimit: one ? 2 : 1, ...LEFT, ...o });
  return VStack({ align: "leading", spacing: one ? 0 : few ? 12 : 7, ...LEFT }, ks.map(p => {
    const own = p.rest[0] === "*", rest = own ? p.rest.slice(1) : p.rest;
    return HStack({ align: "top", spacing: 6, ...LEFT },
      Text(p.k, { font: 28, weight: "bold", color: accent, lineLimit: 1, width: 28 }),
      VStack({ align: "leading", spacing: 1, ...LEFT },
        t(p.m, 15, "semibold", { lineLimit: one ? 2 : 1, ...LEFT }),
        line(own ? "A radical itself" : "Radical " + p.radical, gray),
        few && rest ? line((own ? "Has " : "+ ") + rest, gray) : null,
        one && p.also ? line("Also read " + p.also + " (" + sound(p.also) + ")", gray, { padding: { top: 6 } }) : null));
  }));
};
// three sentences, or the two shortest when three would not fit. A line holds about 20 Japanese or 46 Latin letters
const extra = e => Math.ceil(e[0].length / 20) + Math.ceil(e[1].length / 46) + Math.ceil(e[2].length / 47) - 3;
const sentences = it => { let list = it.ex; if (list.reduce((n, e) => n + extra(e), 0) > 1) { const long = list.reduce((a, b) => extra(b) > extra(a) ? b : a); list = list.filter(e => e !== long); }
  return VStack({ align: "leading", spacing: 12, ...LEFT }, list.map(e => sentence(e, 2))); };

widget = {
  layout: 2,
  initialState: { wordSkip: 0 },
  refreshMinutes: 720,
  actions: { next(ctx) { ctx.state.wordSkip = ((ctx.state.wordSkip || 0) + 1) % N; } },
  timeline(ctx) { return midnights(ctx.now); },   // a new word after each midnight
  render(ctx) {
    const f = ctx.family, it = itemAt(ctx);
    if (f === "small") return VStack({ ...root, align: "leading", spacing: 0 },
      seal(it, ctx.width - 40, 46),
      second(it.k || it.ro, 13, { ...LEFT, padding: { top: 6 } }),
      t(short(it), short(it).length > 13 ? 13 : 15, "semibold", { minScale: 0.87, ...LEFT, padding: { top: 2 } }),
      Spacer({ minLength: 4 }),
      out(LOW, nextBtn(false)));
    if (f === "medium") return ZStack({ ...root, align: "topTrailing" },
      HStack({ spacing: 16, align: "center", ...FULL }, seal(it, 124, 96), words(it, 28)),
      out({ top: -4, trailing: -4 }, round("arrow-right", "Next word", "next")));
    const top = HStack({ spacing: 16, ...LEFT }, seal(it, 124, 96, true), words(it));
    if (f === "extraWide") {
      const side = ctx.height - 40;   // the whole painting, as a square
      return HStack({ ...root, spacing: 32, align: "top" },
        VStack({ align: "leading", spacing: 12, width: ctx.width - 40 - 32 - side, maxHeight: "infinity" }, top, examples(it, true), Spacer({ minLength: 0 }), out(LOW, nextBtn(true))),
        painting(it, side, side, "concentric"));
    }
    return VStack({ ...root, align: "leading", spacing: 12 }, top,
      f === "extraLarge" ? HStack({ spacing: 20, align: "center", ...LEFT, height: BIG }, painting(it, BIG, BIG), madeOf(it)) : examples(it),
      f === "extraLarge" ? sentences(it) : null,
      Spacer({ minLength: 0 }),
      out(LOW, nextBtn(true)));
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    circular: ctx => { const g = itemAt(ctx).g, rows = g.length < 4 ? [g] : g.length < 7 ? [g.slice(0, Math.ceil(g.length / 2)), g.slice(Math.ceil(g.length / 2))] : [g.slice(0, 3), g.slice(3, 7), g.slice(7)];
      return ZStack({ ...FULL }, VStack({ spacing: 0 }, rows.map(r => Text(r, { font: g.length === 1 ? 34 : g.length === 2 ? 24 : g.length < 5 ? 17 : g.length < 7 ? 15 : 12, weight: "bold", lineLimit: 1 })))); },
    rectangular: ctx => { const it = itemAt(ctx); return VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" },
      Text(it.g, { font: 15, weight: "semibold", lineLimit: 1, minScale: 0.6 }),
      Text(it.k ? it.k + " " + it.ro : it.ro, { font: 15, color: "secondary", lineLimit: 1, minScale: 0.6 }),
      Text(short(it), { font: 15, lineLimit: 1, minScale: 0.6 })); },
    inline: ctx => { const it = itemAt(ctx), a = it.g + " " + short(it).toLowerCase(), wide = x => [...x].reduce((n, c) => n + (c > "\u2fff" ? 2 : 1), 0);   // the longest line that fits over the clock
      return Text([it.k ? a + " · " + it.k : a, a, it.g + " · " + (it.k || it.ro), it.g].find(x => wide(x) <= 23) || it.g); },
  },
};
