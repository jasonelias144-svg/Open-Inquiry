"""Extract the Brick files from the DeepSeek record: a label line names the file, the next fenced block is its content."""
import re, sys, pathlib, json
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
L = src.read_text(encoding="utf-8").split("\n")
brick = None; impl = None; files = []; i = 0
head_re = re.compile(r"^(?:## )?\d+\.\s+(?:Implementation:\s+)?`?(bricks/[^`\s]+)`?\s*$")
bare_re = re.compile(r"^`?((?:tests|src|mortar)/[\w/]+\.(?:py|toml|yaml|md)|[\w]+\.(?:py|toml|yaml|cfg))`?\s*$")
while i < len(L):
    line = L[i]
    m = re.match(r"^Brick (\d)", line)
    if m: impl = None
    h = head_re.match(line); b = bare_re.match(line)
    target = None
    if h:
        p = h.group(1)
        brick = "/".join(p.split("/")[:2])
        if p.endswith("/"): impl = p; i += 1; continue
        target = p
    elif b and brick:
        name = b.group(1)
        if name.startswith(("tests/", "src/", "mortar/")): target = brick + "/" + name
        elif impl: target = impl + name
        else: target = brick + "/" + name
    if target:
        j = i + 1
        while j < len(L) and not L[j].startswith("```"): 
            if head_re.match(L[j]) or bare_re.match(L[j]): break
            j += 1
        if j < len(L) and L[j].startswith("```"):
            lang = L[j][3:].strip(); k = j + 1; body = []
            if lang == "markdown":
                # nested fences: end at the last bare ``` before the next "---" rule or next heading
                x = k
                def nxt(x):
                    y = x + 1
                    while y < len(L) and not L[y].strip(): y += 1
                    return L[y] if y < len(L) else "---"
                while x < len(L):
                    if L[x].strip() == "```":
                        n = nxt(x)
                        if n.strip() == "---" or head_re.match(n) or bare_re.match(n) or re.match(r"^(Brick \d|::|## \d|\d+\. )", n): break
                    x += 1
                body = L[k:x]; k = x
            else:
                while k < len(L) and L[k].strip() != "```": body.append(L[k]); k += 1
            files.append({"path": target, "lang": lang, "label_line": i + 1, "start": j + 2, "end": k, "text": "\n".join(body) + "\n"})
            i = k + 1; continue
    i += 1
seen = {}
for f in files:
    seen.setdefault(f["path"], []).append(f["label_line"])
for f in files:
    p = out / f["path"]; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(f["text"], encoding="utf-8")
print(len(files), "blocks;", len(seen), "paths")
for p, ls in seen.items():
    if len(ls) > 1: print("DUPLICATE", p, ls)
json.dump([{k: v for k, v in f.items() if k != "text"} for f in files], open(out / "_index.json", "w"), indent=1)
