"""Make a single-sided print-and-fold edition of the actual eight-panel postal strip."""

import argparse
from pathlib import Path
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import landscape, letter
from reportlab.pdfgen import canvas
from paper import ADDRESSES, slots


def render(path):
    c = canvas.Canvas(str(path), pagesize=landscape(letter), invariant=True)
    c.setTitle("The Folded Post — one-sheet city")
    ink = "#263747"
    red = "#99392e"
    blue = "#dfeaf0"
    tan = "#f1dec6"

    def text(x, y, t, size=10, font="Helvetica", color=ink):
        c.setFont(font, size)
        c.setFillColor(HexColor(color))
        c.drawString(x, y, t)

    def line(x1, y1, x2, y2, color=ink, dash=()):
        c.setStrokeColor(HexColor(color))
        c.setDash(dash)
        c.line(x1, y1, x2, y2)
        c.setDash([])

    def centered(x, y, t, size, font):
        c.setFillColor(HexColor(ink))
        c.setFont(font, size)
        c.drawCentredString(x, y, t)

    text(36, 555, "The Folded Post", 40, "Times-Roman")
    text(
        38,
        529,
        "A two-person paper city   /   First letter from the Baths to the Dyehouse",
        13,
        "Helvetica",
    )
    line(36, 511, 756, 511)
    instructions = [
        "Print this page on one side. Cut around the outside of the strip. Fold along the long center line with the blank sides together.",
        "Glue the two halves back to back. Crease the seven dotted panel boundaries both ways. Start flat with blue faces up.",
        "Use a paper clip or penciled note to keep track of the letter. The first address is the Baths. The first destination is the Dyehouse.",
    ]
    for i, s in enumerate(instructions):
        text(38, 488 - i * 17, s, 10)
    x0 = 36
    cy = 312
    w = 90
    h = 76
    for i, name in enumerate(ADDRESSES):
        x = x0 + i * w
        front, back = slots(i + 1, "brass")
        for face, symbol in ((True, front), (False, back)):
            c.saveState()
            c.translate(x + w / 2, cy + (h / 2 if face else -h / 2))
            if not face:
                c.rotate(180)
            c.setFillColor(HexColor(blue if face else tan))
            c.rect(-w / 2, -h / 2, w, h, stroke=0, fill=1)
            centered(0, 16, name, 14, "Times-Bold")
            centered(0, -3, symbol.upper(), 12, "Helvetica-Bold")
            centered(0, -22, ("PRINTED" if face else "REVERSE"), 7, "Helvetica")
            c.restoreState()
    line(x0, cy, x0 + 8 * w, cy, red, (6, 3))
    for i in range(1, 8):
        line(x0 + i * w, cy - h, x0 + i * w, cy + h, "#63707b", (1, 3))
    c.setStrokeColor(HexColor(ink))
    c.rect(x0, cy - h, 8 * w, 2 * h, fill=0)
    text(36, 204, "One bell", 19, "Times-Bold")
    text(
        36,
        184,
        "One worker folds, then the other carries. Exchange jobs for the return.",
        11,
    )
    rules = [
        "Folder: fold any number of leftmost or rightmost columns inward, up to half the current width. Lift the whole flap",
        "and turn it over onto the unmoved columns. You may also leave the sheet as it is, or undo the most recent fold.",
        "Carrier: the letter stays with its address through a fold. It can wait, or pass up or down one layer when two faces",
        "touch and their slot words match. BRASS fits any slot. You cannot walk sideways between flat panels.",
        "Write each fold and the letter's new address below. You have six bells. Start the return with the paper flat again.",
    ]
    for i, s in enumerate(rules):
        text(36, 164 - i * 15, s, 10)
    for i in range(6):
        x = x0 + i * 120
        text(x, 56, str(i + 1), 10, "Helvetica-Bold", red)
        line(x + 11, 55, x + 111, 55)
    c.showPage()
    c.save()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    render(args.path)
