#!/usr/bin/env python3
"""STE review engine for content/topics and content/capstones.

Usage:  NLTK_DATA=<dir with averaged_perceptron_tagger_eng + punkt_tab> \
        python3 -I scripts/ste_review.py [--baseline <git ref>] [--json out.json] [--files a.json b.json] [--fail-on error|warn]

What it checks (writing rules of ASD-STE100 that a program can test):
  error  LEN        sentence over 25 words (20 in steps, frames and walkthroughs)
  error  CONTRACT   contraction
  error  PUNCT      semicolon, dash, exclamation mark, "etc.", "e.g.", "i.e."
  error  WORD       common non-STE word (own list below, NOT the official dictionary)
  warn   PASSIVE    be + past participle
  warn   PERFECT    have + past participle (perfect tense)
  warn   PROGRESS   be + -ing (progressive tense)
  warn   MODAL      would, could, should, might (use must, can, will)
  warn   GERUND     -ing verb or noun that is not a technical term of the file
  warn   CLUSTER    more than 3 nouns in a row
  warn   FIGURE     idiom or figurative phrase (own list)
  warn   PARA       paragraph of more than 6 sentences
  warn   NUMDRIFT  with --baseline: a number that the old text had and the new text lacks, or the reverse
  info   TERMS      the same thing named two ways in one file (own synonym groups)
Not checked (needs the licensed ASD-STE100 dictionary or a human): approved vocabulary, one word one
meaning, article use, noun-verb homographs, whether the meaning still matches the source.
shortcut: POS tagger is NLTK's perceptron model, about 95 percent accurate; passive and cluster hits are hints, not proof.
"""
import argparse, collections, glob, json, os, re, subprocess, sys
import nltk
from nltk.tokenize import sent_tokenize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = re.compile(r"steps\[\d+\]\.explanation|frames\[|walkthrough\[\d+\]\.explanation")

BANNED = {
    "utilize": "use", "utilise": "use", "utilizes": "uses", "prior to": "before", "in order to": "to",
    "approximately": "about", "commence": "start", "terminate": "stop", "initiate": "start", "demonstrate": "show",
    "demonstrates": "shows", "facilitate": "help", "assist": "help", "obtain": "get", "numerous": "many",
    "sufficient": "enough", "subsequently": "then", "additionally": "also", "furthermore": "also",
    "nevertheless": "but", "via": "through, by", "whereas": "but", "whilst": "while", "ensure": "make sure",
    "ensures": "makes sure", "require": "need", "requires": "needs", "required": "needed", "requirement": "need",
    "perform": "do", "performs": "does", "utilization": "use", "leverage": "use", "approximate": "about",
    "typically": "usually", "essentially": "(cut)", "basically": "(cut)", "simply": "(cut)", "just": "(cut or only)",
    "quite": "(cut)", "really": "(cut)", "roughly": "about",
}
FIGURE = [
    "hot path", "falls over", "fall over", "bites", "under the hood", "rule of thumb", "silver bullet", "tip of the iceberg",
    "game changer", "in a nutshell", "ballpark", "sweet spot", "a lot of", "piggyback", "bake in", "baked in", "kick off",
    "on the fly", "out of the box", "bottleneck", "thundering herd", "blast radius", "fire and forget", "swallow", "melt down",
    "meltdown", "snowball", "domino", "tripwire", "escape hatch", "tax on", "pays for", "pay for", "lands on", "land on",
]
SYN = {
    "database/data store": [r"\bdata ?base\b", r"\bdata store\b", r"\bdatastore\b"],
    "server/machine/host": [r"\bservers?\b", r"\bmachines?\b", r"\bhosts?\b"],
    "request/call/query": [r"\brequests?\b", r"\bcalls?\b", r"\bqueries\b|\bquery\b"],
    "fail/break/crash": [r"\bfail(s|ed|ure)?\b", r"\bbreaks?\b|\bbroke(n)?\b", r"\bcrash(es|ed)?\b"],
}
ING_OK = set("""caching scaling routing indexing sharding logging tracing networking messaging streaming processing hashing locking
balancing sampling buffering ranking monitoring steering draining timing grouping batching pipelining queuing polling paging
bucketing heartbeating replicating partitioning retrying throttling shedding tuning provisioning clustering ordering batching
streaming testing deploying hosting encoding decoding scheduling rollback sizing bootstrapping handling coding consensus
nothing something anything everything morning evening during string ring spring king thing ceiling building ending setting
spending ping pong boarding wing sibling lightning sibling underlying existing missing remaining following increasing decreasing
growing missing running working open-ended""".split())
ADJ_PASSIVE = set("""based related different overloaded committed impaired known called supposed used designed stale unhealthy
tired united limited advanced detailed required needed expected connected prepared allowed distributed gone done finished left""".split())
CONTRACT = re.compile(r"\b\w+(n't|n’t|'re|’re|'ll|’ll|'ve|’ve|'d|’d|'m|’m)\b|\b(it|that|there|here|what|he|she|who)(?:'s|’s)\b", re.I)
BE = {"is", "are", "was", "were", "be", "been", "being", "am"}
HAVE = {"has", "have", "had"}
LITERAL = ["overloaded; don't retry", "don't-retry"]  # error text quoted from a source
MODAL = {"would", "could", "should", "might", "shall"}

def extract(path):
    out = subprocess.run(["node", os.path.join(ROOT, "scripts/ste.mjs"), "extract", path, "/dev/stdout"],
                         capture_output=True, text=True, cwd=ROOT)
    if out.returncode: raise SystemExit(out.stderr)
    return json.loads(out.stdout)

def baseline_text(path, ref):
    try:
        raw = subprocess.check_output(["git", "show", f"{ref}:{path}"], cwd=ROOT, stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return None
    import tempfile  # a unique file: several reviews can run at once
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
        f.write(raw)
    try:
        return extract(f.name)
    finally:
        os.unlink(f.name)

def terms_of(path):
    d = json.load(open(os.path.join(ROOT, path)))
    ts = [d.get("title", "")] + [g["term"] for g in d.get("glossary", [])]
    return {w.lower() for t in ts for w in re.findall(r"[A-Za-z]+", t)}

NUM_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "twelve": 12, "twenty": 20, "hundred": 100, "thousand": 1000, "million": 10**6, "billion": 10**9}
def numbers(text):
    nums = collections.Counter()
    for m in re.findall(r"\d[\d,]*(?:\.\d+)?", text):
        m = m.replace(",", "").rstrip(".")
        if "." in m or int(m) > 10: nums[m] += 1  # small whole numbers are ordinal noise
    for w in re.findall(r"\b(" + "|".join(NUM_WORDS) + r")\b", text.lower()):
        if NUM_WORDS[w] > 10: nums[str(NUM_WORDS[w])] += 1
    return nums

def syllables(w):
    w = w.lower(); n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and n > 1: n -= 1
    return max(n, 1)

def review(path, baseline):
    texts = extract(path); okterms = terms_of(path) | ING_OK
    finds = []; words = 0; sents = 0; long_ = 0; syl = 0
    def add(sev, rule, key, msg, sentence=""):
        finds.append({"file": path, "sev": sev, "rule": rule, "key": key, "msg": msg, "text": sentence[:140]})
    for key, text in texts.items():
        if key.endswith("formula"): continue
        for lit in LITERAL: text = text.replace(lit, "LITERAL")
        limit = 20 if PROC.search(key) else 25
        paras = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
        for p in paras:
            ss = sent_tokenize(p)
            if len(ss) > 6: add("warn", "PARA", key, f"{len(ss)} sentences in one paragraph", p)
            for s in ss:
                toks = nltk.word_tokenize(s)
                wc = len([t for t in toks if re.search(r"\w", t)])
                words += wc; sents += 1; syl += sum(syllables(t) for t in toks if re.search(r"[A-Za-z]", t))
                if wc > limit: long_ += 1; add("error", "LEN", key, f"{wc} words (max {limit})", s)
                low = s.lower()
                if CONTRACT.search(s): add("error", "CONTRACT", key, "contraction", s)
                if re.search(r"[;—–!]| - |\be\.g\.|\bi\.e\.|\betc\.", s): add("error", "PUNCT", key, "semicolon, dash, !, e.g., i.e. or etc.", s)
                for w, fix in BANNED.items():
                    if re.search(r"\b" + re.escape(w) + r"\b", low): add("error", "WORD", key, f"'{w}' -> {fix}", s)
                for f in FIGURE:
                    if f in low: add("warn", "FIGURE", key, f"figurative or loose phrase '{f}'", s)
                tags = nltk.pos_tag(toks)
                for i, (w, t) in enumerate(tags):
                    lw = w.lower()
                    if lw in MODAL: add("warn", "MODAL", key, f"'{lw}' -> must, can or will", s)
                    nxt = [(x.lower(), tg) for x, tg in tags[i + 1:i + 4]]
                    vb = next(((x, tg) for x, tg in nxt if tg not in ("RB", "RBR")), None)
                    if lw in BE and vb and vb[1] == "VBN" and vb[0] not in ADJ_PASSIVE:
                        add("warn", "PASSIVE", key, f"'{lw} {vb[0]}'", s)
                    if lw in BE and vb and vb[1] == "VBG" and vb[0] not in okterms:
                        add("warn", "PROGRESS", key, f"'{lw} {vb[0]}'", s)
                    if lw in HAVE and vb and vb[1] == "VBN": add("warn", "PERFECT", key, f"'{lw} {vb[0]}'", s)
                    if t == "VBG" and lw not in okterms and not (lw in BE):
                        add("warn", "GERUND", key, f"'{lw}'", s)
                run = 0
                for w, t in tags + [("", "")]:
                    if t.startswith("NN"): run += 1
                    else:
                        if run > 3: add("warn", "CLUSTER", key, f"{run} nouns in a row", s)
                        run = 0
    alltext = " ".join(texts.values()).lower()
    for name, pats in SYN.items():
        used = [(re.search(p, alltext) and len(re.findall(p, alltext))) or 0 for p in pats]
        if sum(1 for u in used if u >= 3) >= 2:
            add("info", "TERMS", "-", f"{name}: counts {used}")
    if baseline:
        old = baseline_text(path, baseline)
        if old:
            co, cn = collections.Counter(), collections.Counter()
            for k, v in old.items(): co.update(numbers(v))
            for k, v in texts.items(): cn.update(numbers(v))
            for n in (set(co) - set(cn)): add("warn", "NUMDRIFT", "-", f"number {n} is in the old text only")
            for n in (set(cn) - set(co)): add("warn", "NUMDRIFT", "-", f"number {n} is in the new text only")
    fk = 0.39 * (words / max(sents, 1)) + 11.8 * (syl / max(words, 1)) - 15.59
    return finds, {"words": words, "sentences": sents, "avg_len": round(words / max(sents, 1), 1), "over_limit": long_, "fk_grade": round(fk, 1)}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline"); ap.add_argument("--json"); ap.add_argument("--files", nargs="*")
    ap.add_argument("--fail-on", default="error")
    a = ap.parse_args()
    files = a.files or sorted(glob.glob(os.path.join(ROOT, "content/topics/*.json")) + glob.glob(os.path.join(ROOT, "content/capstones/*.json")))
    files = [os.path.relpath(os.path.abspath(f), ROOT) for f in files]
    allf, rows = [], []
    for f in files:
        fi, st = review(f, a.baseline); allf += fi
        c = collections.Counter(x["sev"] for x in fi); rows.append((f, st, c))
    print(f"{'file':52} {'words':>6} {'avg':>5} {'FK':>5} {'err':>4} {'warn':>5}")
    for f, st, c in rows:
        print(f"{f.replace('content/', ''):52} {st['words']:6} {st['avg_len']:5} {st['fk_grade']:5} {c['error']:4} {c['warn']:5}")
    byrule = collections.Counter((x["sev"], x["rule"]) for x in allf)
    print("\nBy rule:", ", ".join(f"{r}={n}" for (s, r), n in sorted(byrule.items())))
    if a.json: json.dump(allf, open(a.json, "w"), indent=1)
    bad = sum(1 for x in allf if x["sev"] == "error" or (a.fail_on == "warn" and x["sev"] == "warn"))
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
