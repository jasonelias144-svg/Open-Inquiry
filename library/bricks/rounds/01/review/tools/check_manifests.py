import sys, pathlib, re, yaml
REQ = ["name","version","status","owner","provides","requires","api_surface","invariants",
       "falsifiable_claims","test_command","build_command","hermetic","test_categories_present"]
CATS = {"unit","contract","property","composition","claims"}
root = pathlib.Path(sys.argv[1])
for b in ["tokens","embeddings","typed_attention","control_gate","experiment"]:
    m = yaml.safe_load((root/b/"brick.yaml").read_text())
    probs = [f"missing {k}" for k in REQ if k not in m]
    if not re.match(r"^\d+\.\d+\.\d+", str(m.get("version",""))): probs.append("bad version")
    if m.get("status") not in {"draft","experimental","stable","deprecated","archived"}: probs.append("bad status")
    for r in m.get("requires") or []:
        if not {"name","version"} <= set(r): probs.append(f"bad require {r}")
    present = {p.name for p in (root/b/"tests").iterdir() if p.is_dir() and p.name in CATS}
    declared = set(m.get("test_categories_present") or [])
    if declared != present: probs.append(f"declared {sorted(declared)} vs dirs {sorted(present)}")
    ext = [r for r in (m.get("requires") or []) if r["name"] not in ("tokens","embeddings","typed_attention","control_gate")]
    print(f"{b:16s} status={m.get('status'):12s} hermetic={m.get('hermetic')} external={[(r['name'], r['version']) for r in ext]} claims={len(m.get('falsifiable_claims') or [])} problems={probs or 'none'}")
