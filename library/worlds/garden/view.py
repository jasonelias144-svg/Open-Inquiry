"""Paint the recorded living branches, resources and electrode rafts on the same map."""

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from world import W, H, SEASON


def font(size, bold=False):
    for path in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans"
        + ("-Bold" if bold else "")
        + ".ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-"
        + ("Bold" if bold else "Regular")
        + ".ttf",
    ]:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass
    return ImageFont.load_default()


def draw(world):
    scale = 2
    board_w = W * scale
    board_h = H * scale
    fw, fh = board_w + 64, board_h + 210
    canvas = Image.new("RGB", (fw, fh), "#101c1a")
    d = ImageDraw.Draw(canvas)
    d.text((32, 18), "Fractal garden", font=font(39, True), fill="#f0eddb")
    d.text(
        (fw - 32, 29),
        f"SEASON {world.tick // SEASON + 1:02d}   /   TICK {world.tick:04d}",
        font=font(22),
        fill="#c3cdbb",
        anchor="ra",
    )
    h = world.land
    terrain = np.dstack(
        (
            9 + 22 * h.soil + 25 * h.light,
            18 + 29 * h.water + 19 * h.light,
            19 + 33 * h.water + 6 * h.soil,
        )
    )
    back = Image.fromarray(terrain.astype("uint8")).resize(
        (board_w, board_h), Image.Resampling.BICUBIC
    )
    offset = (32, 84)
    b = ImageDraw.Draw(back)

    def xy(x, y):
        return (round(x * scale), round(y * scale))

    for x, y in h.springs:
        cx, cy = xy(x, y)
        for r in (6, 13, 20):
            b.arc(
                (cx - r, cy - r * 0.55, cx + r, cy + r * 0.55),
                10,
                165,
                fill="#74bac8",
                width=1,
            )
    for px, py, _, sign in h.poles:
        cx, cy = xy(px, py)
        b.polygon(
            [(cx, cy - 8), (cx + 8, cy), (cx, cy + 8), (cx - 8, cy)],
            outline="#def0ae",
            width=2,
        )
    sunx, suny = xy(*h.sun)
    for rad in (13, 20):
        b.ellipse(
            (sunx - rad, suny - rad, sunx + rad, suny + rad), outline="#d6ba6a", width=1
        )
    b.ellipse((sunx - 6, suny - 6, sunx + 6, suny + 6), fill="#fce29b")
    for p in sorted(world.plants.values(), key=lambda v: (v.plane, v.born)):
        if not p.parents or len(p.parents) == 1:
            base, leaf = (
                ((163, 95, 56), (255, 210, 118))
                if p.plane == 0
                else ((47, 127, 120), (139, 238, 191))
            )
        else:
            base, leaf = (
                ((152, 91, 99), (255, 197, 179))
                if p.plane == 0
                else ((118, 97, 149), (223, 202, 249))
            )
        colors = [
            tuple(int(a + (z - a) * i / 6) for a, z in zip(base, leaf))
            for i in range(7)
        ]
        for x0, y0, x1, y1, depth in p.segments:
            b.line(
                (xy(x0, y0), xy(x1, y1)), fill=colors[depth], width=max(1, 5 - depth)
            )
        cx, cy = xy(p.x, p.y)
        b.ellipse((cx - 2, cy - 2, cx + 2, cy + 2), fill=leaf)
    for r in world.rafts.values():
        cx, cy = xy(r.x, r.y)
        b.line(
            [(cx - 6, cy), (cx, cy - 5), (cx + 6, cy), (cx, cy + 5), (cx - 6, cy)],
            fill="#f7f1e6",
            width=2,
        )
        for i, (dx, dy) in enumerate([(-6, 0), (6, 0), (0, -5), (0, 5)]):
            col = "#ffcc59" if i == r.last_action else "#edf4e9"
            b.ellipse((cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2), fill=col)
    canvas.paste(back, offset)
    y = fh - 105
    s = world.stats()
    for x, color, label in [
        (33, "#f3c577", "Amber plane"),
        (230, "#96dfbb", "Teal plane"),
        (405, "#e2bcdc", "Hybrid"),
        (545, "#f1eadb", "Mobile seed"),
    ]:
        d.ellipse((x, y + 6, x + 11, y + 17), fill=color)
        d.text((x + 19, y), label, font=font(20), fill="#e8e6d7")
    d.text(
        (32, fh - 59),
        f"{s['rooted']} rooted     {s['mobile']} moving     {s.get('hybrids', 0)} hybrids born     {s['living_segments']:,} living branch segments",
        font=font(23),
        fill="#e8e6d7",
    )
    return canvas


def film(frames, path):
    images = []
    for frame in frames:
        with Image.open(frame) as img:
            img.thumbnail((850, 620))
            images.append(
                img.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT)
            )
    if images:
        images[0].save(
            path,
            save_all=True,
            append_images=images[1:],
            duration=150,
            loop=0,
            disposal=2,
            optimize=False,
        )
