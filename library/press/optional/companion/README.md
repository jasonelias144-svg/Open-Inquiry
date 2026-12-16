# companion/ — index + companion (AI Stream, deterministic v0)

No network, no paid AI. Everything comes from the pipeline build output (`chapters.json`, `chapters/*.md` heading `{#id}` anchors).

See the [public guide](../../PUBLIC-GUIDE.md) for setup. The main pipeline supplies the heading IDs and generates its own companion output. The older make.sh wrapper remains as a historical example.

## Notes
- Volumes are read from chapters.json. If the volume split changes, re-run build_companion.py (make.sh does).
  Same-volume index refs are guarded with `query(label(..))`, so a stale index-vol file prints `Vol N, §x.y` instead of failing.
- Cross-volume refs print `Vol N, §C.S` (chapter order . section number).
- Index tuning knobs: `MAX_TERMS`, `MAX_ANCHORS`, `STOP`, `EXTRA`, `ADJ` in build_index.py. `The_Living_Codex.txt` export artifact is excluded.
- `dev_split.py` is obsolete (dev-only); not used by anything.
