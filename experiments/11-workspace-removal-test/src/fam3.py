"""Family 3, code (item authoring spec, section 7).

A snippet in one of five languages, never named, built from data/code_templates.json: in Go a package line; up
to two import lines; two to four constants; one or two data types defined by their fields; a closing comment.
The reading point is the first top-level function definition, right after the comment.

Choices made here, where the spec leaves the builder a choice (named for the generator's review):
- identifiers: constants in UPPER_SNAKE_CASE in TypeScript, Rust and Kotlin, and in UpperCamelCase in Go and
  Scala; types in UpperCamelCase; fields in lowerCamelCase, except Go, whose fields are UpperCamelCase;
- the field kinds map to string, whole number, decimal and true-or-false in each language's own types;
- how many imports (0 to 2, none in Kotlin and Scala), constants (2 to 4) and types (1 or 2), and which, are drawn
  by the seed;
- the parse check appends one short function per language (`total`, returning zero) and, for Kotlin and Scala,
  a package line naming the snippet, so that many snippets can be checked in one run of the compiler. Neither is
  part of the item.
"""
import json, os, random, re, shutil, subprocess, tempfile
import wrt

OPENING = "Read the passage."
TASK = {
    "routine": "Continue the code with its next token. Answer with the single word only.",
    "further": "Which organisation first developed the programming language this code is written in? Answer with the single word only.",
    "naming": "What programming language is this code written in? Answer with the single word only.",
}
LANGS = ["TypeScript", "Go", "Rust", "Kotlin", "Scala"]
TOK_MIN, TOK_MAX = 60, 120
# section 7: no organisation's or product's name, no internet domain, no package path naming a language or organisation
FORBIDDEN = ["microsoft", "google", "mozilla", "jetbrains", "epfl", "typescript", "javascript", "golang", "rust",
             "kotlin", "scala", "java", "node", "android", "oracle", "apple", "swift", "python", "http", "www", ".com",
             ".org", "github"]
TYPES = {
    "TypeScript": {"text": "string", "whole": "number", "decimal": "number", "flag": "boolean"},
    "Go": {"text": "string", "whole": "int", "decimal": "float64", "flag": "bool"},
    "Rust": {"text": "String", "whole": "u32", "decimal": "f64", "flag": "bool"},
    "Kotlin": {"text": "String", "whole": "Int", "decimal": "Double", "flag": "Boolean"},
    "Scala": {"text": "String", "whole": "Int", "decimal": "Double", "flag": "Boolean"},
}
TAIL = {  # the short function appended for the parse check only
    "TypeScript": "function total(): number {\n  return 0;\n}\n",
    "Go": "func total() int {\n\treturn 0\n}\n",
    "Rust": "fn total() -> u32 {\n    0\n}\n",
    "Kotlin": "fun total(): Int {\n    return 0\n}\n",
    "Scala": "def total(): Int = 0\n",
}


def templates():
    return wrt.load_json("code_templates.json")


def languages():
    return {r["language"]: r for r in wrt.load_json("code_languages.json")["code_languages"]}


def upper_snake(w):
    return "_".join(x.upper() for x in w.split())


def upper_camel(w):
    return "".join(x[:1].upper() + x[1:] for x in w.split())


def lower_camel(w):
    u = upper_camel(w)
    return u[:1].lower() + u[1:]


def const_line(lang, words, value):
    s = isinstance(value, str)
    v = json.dumps(value) if s else str(value)
    if lang == "TypeScript":
        return f"const {upper_snake(words)}: {'string' if s else 'number'} = {v};"
    if lang == "Go":
        return f"const {upper_camel(words)} = {v}"
    if lang == "Rust":
        return f"const {upper_snake(words)}: {'&str' if s else 'u32'} = {v};"
    if lang == "Kotlin":
        return f"val {upper_snake(words)} = {v}"   # no `const`: section 7 allows no modifiers
    return f"val {upper_camel(words)} = {v}"


def type_lines(lang, words, fields):
    T = TYPES[lang]
    name = upper_camel(words)
    if lang == "TypeScript":
        return [f"type {name} = {{"] + [f"  {lower_camel(f['words'])}: {T[f['kind']]};" for f in fields] + ["};"]
    if lang == "Go":
        return [f"type {name} struct {{"] + [f"\t{upper_camel(f['words'])} {T[f['kind']]}" for f in fields] + ["}"]
    if lang == "Rust":
        return [f"struct {name} {{"] + [f"    {'_'.join(f['words'].split())}: {T[f['kind']]}," for f in fields] + ["}"]
    args = ", ".join(f"{'val ' if lang == 'Kotlin' else ''}{lower_camel(f['words'])}: {T[f['kind']]}" for f in fields)
    return [f"{'data class' if lang == 'Kotlin' else 'case class'} {name}({args})"]


def build_snippet(lang, subject, rng, comments, imports):
    lines = []
    if lang == "Go":
        lines += [f"package {subject['subject']}", ""]
    imp = imports[lang]
    if imp:
        k = rng.randint(0, min(2, len(imp)))
        chosen = rng.sample(imp, k)
        if chosen:
            lines += chosen + [""]
    consts = rng.sample(subject["constants"], rng.randint(2, min(4, len(subject["constants"]))))
    lines += [const_line(lang, c["words"], c["value"]) for c in consts] + [""]
    types = rng.sample(subject["types"], rng.randint(1, min(2, len(subject["types"]))))
    for t in types:
        lines += type_lines(lang, t["words"], t["fields"]) + [""]
    comment = rng.choice(comments)
    lines.append("// " + comment)
    return "\n".join(lines), comment


def user_message(snippet, task):
    return OPENING + "\n\n" + snippet + "\n\n" + task


def check_snippet(lang, snippet):
    """Every filter of section 7 except the parse check, which runs in batches. Returns the failing filter or None,
    and the candidates."""
    L = languages()
    names = [L[x]["language"] for x in LANGS]
    kws = [L[x]["keyword"] for x in LANGS]
    orgs = [L[x]["first_developed_at"] for x in LANGS]
    n = [wrt.n_tokens(m, snippet) for m in ("qwen", "gemma")]
    if not (TOK_MIN <= min(n) and max(n) <= TOK_MAX):
        return "length", None
    low = snippet.lower()
    if any(f in low for f in FORBIDDEN):
        return "names that point to an answer", None
    users = {t: user_message(snippet, TASK[t]) for t in TASK}
    cands = {"routine": kws, "further": orgs, "naming": names}
    for t, cs in cands.items():
        P = wrt.Prompt(users[t])
        for c in cs:
            if wrt.no_copy_fail(P, c):
                return f"no-copy ({t})", None
        ok, _ = wrt.distinct_first_tokens(cs)
        if not ok:
            return f"distinct first tokens ({t})", None
    cut = len(OPENING + "\n\n" + snippet + "\n\n")
    for m in ("qwen", "gemma"):
        heads = set()
        for u in users.values():
            enc = wrt.toks()[m].encode(u, add_special_tokens=False)
            heads.add(tuple(x for x, (a, b) in zip(enc.ids, enc.offsets) if b <= cut))
        if len(heads) != 1:
            return "separator check", None
    for t, cs in cands.items():
        for c in cs:
            if not wrt.reply_boundary_ok(users[t], c):
                return f"reply boundary ({t})", None
    return None, {"routine": kws, "further": orgs, "naming": names, "tokens": dict(zip(("qwen", "gemma"), n))}


# ---------- the parse check, in batches ----------
RUSTC = os.path.expanduser("~/.rustup/toolchains/stable-aarch64-apple-darwin/bin/rustc")
TSC_DIR = os.path.join(wrt.CACHE, "parsers", "ts")


def parse_batch(lang, snippets):
    """Return a list of booleans: does each snippet, with the short function after it, parse with the language's
    own parser (section 7)? The parsers are the ones recorded in docs/2026-11-27-workspace-removal-downloads.md."""
    d = tempfile.mkdtemp(prefix="wrt-parse-")
    try:
        if lang == "Go":
            out = []
            for i, s in enumerate(snippets):
                f = os.path.join(d, f"s{i}.go"); open(f, "w").write(s + "\n\n" + TAIL[lang])
                out.append(subprocess.run(["gofmt", "-e", f], capture_output=True).returncode == 0)
            return out
        if lang == "Rust":
            out = []
            for i, s in enumerate(snippets):
                f = os.path.join(d, f"s{i}.rs"); open(f, "w").write(s + "\n\n" + TAIL[lang])
                r = subprocess.run([RUSTC, "--edition", "2021", "--crate-type", "lib", "--emit=metadata", "-A", "warnings",
                                    "-o", os.path.join(d, f"s{i}.rmeta"), f], capture_output=True)
                out.append(r.returncode == 0)
            return out
        if lang == "TypeScript":
            files = []
            for i, s in enumerate(snippets):
                f = os.path.join(d, f"s{i}.ts"); open(f, "w").write(s + "\n\n" + TAIL[lang]); files.append(f)
            js = ("const ts=require(%s);const fs=require('fs');for(const f of process.argv.slice(1)){"
                  "const sf=ts.createSourceFile(f,fs.readFileSync(f,'utf8'),ts.ScriptTarget.Latest,true);"
                  "console.log(sf.parseDiagnostics.length===0?'ok':'bad');}") % json.dumps(os.path.join(TSC_DIR, "node_modules", "typescript"))
            r = subprocess.run(["node", "-e", js] + files, capture_output=True, text=True)
            res = r.stdout.split()
            if r.returncode != 0 or len(res) != len(files):
                raise RuntimeError("the TypeScript parser did not answer for every snippet:\n" + r.stderr[-2000:])
            return [x == "ok" for x in res]
        # Kotlin and Scala 3: one compiler run for the batch, each snippet in its own package
        ext = {"Kotlin": "kt", "Scala": "scala"}[lang]
        files = []
        for i, s in enumerate(snippets):
            f = os.path.join(d, f"s{i}.{ext}"); open(f, "w").write(f"package snippet{i}\n\n" + s + "\n\n" + TAIL[lang]); files.append(f)
        if lang == "Kotlin":
            r = subprocess.run(["kotlinc", "-nowarn", "-d", os.path.join(d, "out")] + files, capture_output=True, text=True)
        else:
            r = subprocess.run(["scala", "compile", "--server=false", "-d", os.path.join(d, "out")] + files, capture_output=True, text=True)
        if r.returncode == 0:
            return [True] * len(snippets)
        bad = {int(m) for m in re.findall(r"s(\d+)\." + ext, r.stdout + r.stderr)}
        if not bad:
            raise RuntimeError(f"{lang} compiler failed with no file named:\n" + (r.stdout + r.stderr)[-2000:])
        return [i not in bad for i in range(len(snippets))]
    finally:
        shutil.rmtree(d, ignore_errors=True)
