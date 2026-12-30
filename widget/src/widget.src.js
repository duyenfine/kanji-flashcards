// Word of the day from the "Kanji Cards" app: one of its 300 JLPT N5 words each day, in the order the app teaches them.
// word | kana (empty if the word is kana) | romaji | kind | meaning | example = romaji = English ^ second example
// To stay under the size limit the list is packed: each sign in KEY stands for the text after it. LIST is the plain list.
const KEY = `@KEY@`;
const WD = `@DATA@`;
const LIST = KEY.split("~").reduceRight((d, k) => d.split(k[0]).join(k.slice(1)), WD);
const ITEMS = LIST.split("~").map((row, i) => { const [g, k, ro, pos, m, ex] = row.split("|"); return { n: i + 1, g, k, ro, pos, m: m[0].toUpperCase() + m.slice(1), ex: ex.split("^").map(e => e.split("=")) }; });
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
const PIC = 128;
const examples = (it, plain) => !plain
  ? HStack({ spacing: 12, align: "center", ...LEFT, height: PIC }, painting(it, PIC, PIC), sentence(it.ex.reduce((a, b) => b.join("").length < a.join("").length ? b : a), 3))
  : VStack({ align: "leading", spacing: 12, ...LEFT, height: PIC, frameAlign: "topLeading" }, it.ex.map(e => sentence(e)));
const nextBtn = big => big ? main("Next word", "next", undefined, { icon: "arrow-right", maxWidth: "infinity" }) : quiet("Next", "next", undefined, { icon: "arrow-right", maxWidth: "infinity" });
// the next days' words, one line each
const comingUp = (ctx, n) => VStack({ align: "leading", spacing: 0, ...LEFT }, second("Coming up", 15, { height: 24 }),
  Array.from({ length: n }, (_, k) => itemAt(ctx, k + 1)).map(o => HStack({ spacing: 12, height: 36, maxWidth: "infinity" }, t(o.g, 17, "semibold"), Spacer({ minLength: 8 }), second(short(o), 15))));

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
    return VStack({ ...root, align: "leading", spacing: 12 },
      top, examples(it),
      f === "extraLarge" ? comingUp(ctx, 4) : null,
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
