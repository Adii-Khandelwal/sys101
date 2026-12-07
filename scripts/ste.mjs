// STE helper: `extract <slug> <out.json>` writes {path: text} for every prose field;
// `apply <slug> <in.json>` writes edited text back; `lint <slug|file.json>` flags sentences against core ASD-STE100 rules.
// shortcut: lint checks length, passive, -ing, contractions, punctuation only; no dictionary check, upgrade if a licensed word list is supplied.
import fs from "node:fs";

const SKIP_KEY = /^(slug|id|url|group|prerequisites|company|verifiedOn|published|figure|svg|diagram|comparisonDiagram|postId|level|teaches|value|term|interviewRelevance|title|pullQuote|stepper|correct)$/;
const isProse = (s) => !s.startsWith("<svg") && !/^https?:/.test(s) && s.split(/\s+/).length >= 3;

function* walk(x, p = "") {
  if (Array.isArray(x)) { for (let i = 0; i < x.length; i++) yield* walk(x[i], `${p}[${i}]`); }
  else if (x && typeof x === "object") {
    for (const [k, v] of Object.entries(x)) {
      if (k === "pullQuote" || (k !== "frames" && SKIP_KEY.test(k) && typeof v !== "object")) continue;
      yield* walk(v, p ? `${p}.${k}` : k);
    }
  } else if (typeof x === "string" && isProse(x)) yield [p, x];
}
function set(o, path, v) {
  const ks = path.split(/[.\[\]]+/).filter(Boolean), last = ks.pop();
  let t = o; for (const k of ks) t = t[k]; t[last] = v;
}
const file = (s) => (s.endsWith(".json") ? s : `content/topics/${s}.json`);

const SENT = /(?<=[.!?])\s+(?=[A-Z"“(])/;
const BE = /\b(is|are|was|were|be|been|being)\s+(\w+ly\s+)?(\w+(ed|en)|made|done|run|built|sent|kept|set|read|held|shown|seen|given|known|taken|written)\b/i;
const OK_ED = /\b(is|are|was|were|be)\s+(used to|supposed|based|different|related|called|designed)\b/i;
export function lint(text, limit = 25) {
  const out = [];
  for (const s of text.split(/\n+/).flatMap((l) => l.split(SENT))) {
    const w = s.trim().split(/\s+/).filter(Boolean);
    if (!w.length) continue;
    if (w.length > limit) out.push(`long(${w.length}): ${s.slice(0, 70)}`);
    if (BE.test(s) && !OK_ED.test(s)) out.push(`passive?: ${s.slice(0, 70)}`);
    if (/n't|'re|'ll|'ve|’re|’ll|’ve|n’t|\b\w+['’]s\b(?=\s+(a|the|not|been|going))/i.test(s)) out.push(`contraction: ${s.slice(0, 70)}`);
    if (/[;—–]| - /.test(s)) out.push(`punct(;/dash): ${s.slice(0, 70)}`);
    const ing = s.match(/\b(?!during\b|nothing\b|something\b|anything\b|everything\b|thing\b|string\b|ring\b|bring\b|spring\b|king\b)\w{3,}ing\b/gi);
    if (ing && ing.length > 1) out.push(`-ing x${ing.length} (${[...new Set(ing)].join(",")}): ${s.slice(0, 50)}`);
  }
  return out;
}

const [cmd, a, b] = process.argv.slice(2);
if (cmd === "extract") {
  const d = JSON.parse(fs.readFileSync(file(a), "utf8"));
  fs.writeFileSync(b, JSON.stringify(Object.fromEntries(walk(d)), null, 1));
} else if (cmd === "apply") {
  const d = JSON.parse(fs.readFileSync(file(a), "utf8"));
  const edits = JSON.parse(fs.readFileSync(b, "utf8"));
  for (const [p, v] of Object.entries(edits)) { if (typeof v !== "string") throw new Error("bad " + p); set(d, p, v); }
  fs.writeFileSync(file(a), JSON.stringify(d, null, 2) + "\n");
} else if (cmd === "lint") {
  const src = a.endsWith(".json") && !a.includes("content/") ? JSON.parse(fs.readFileSync(a, "utf8")) : Object.fromEntries(walk(JSON.parse(fs.readFileSync(file(a), "utf8"))));
  let n = 0, total = 0;
  for (const [p, t] of Object.entries(src)) {
    const lim = /steps\[\d+\]\.explanation|frames/.test(p) ? 20 : 25;
    for (const m of lint(t, lim)) { n++; if (n <= 60) console.log(`${p}  ${m}`); }
    total += t.split(/\s+/).length;
  }
  console.log(`${n} flags in ${total} words`);
}
