# cover/ — automated type-led cover v0 (🪴)

`render_cover.py` fills `cover.svg.tmpl` from book.json (`title`, `subtitle`, `author`, `phase`, `volumes[].n`) and rasterises it with `rsvg-convert` (apt: librsvg2-bin). Python stdlib only.

```sh
python3 cover/render_cover.py path/to/book.json --out out/cover               # cover.png 1600x2560, cover-thumb.png 400x640, cover.svg
python3 cover/render_cover.py path/to/book.json --volume 2 --out out/cover    # cover-vol-2.png, cover-vol-2-thumb.png, cover-vol-2.svg ("Volume 2 of M")
for n in $(jq '.volumes[].n' book.json); do python3 cover/render_cover.py book.json --volume $n --out out/cover; done
```
M = the length of `volumes`. Unknown `--volume` exits with an error. Empty subtitle or author is left out.
Design: black ground, white EB Garamond type, one thin grey rule, no art or logos.
Use `cover.png` for `--epub-cover-image`. Samples are in `cover/samples/`; `samples/book.json` is test data with a placeholder author.
