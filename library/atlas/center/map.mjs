import { buildPavilion } from "../blocks/pavilion.mjs";
const colors = {
  wood: "#ac8458",
  clay: "#c28364",
  turf: "#88a876",
  sand: "#d9c79b",
  leaf: "#5b875c",
  stone: "#85928a",
  copper: "#b56e47",
  glass: "#8ebabb",
  lamp: "#ecc373",
};
export function drawPlan(canvas, stations, zone) {
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  const blocks = new Map();
  buildPavilion(
    (x, y, z, m) => blocks.set([x, y, z].join(","), { x, y, z, m }),
    stations,
  );
  const p = (x, y, z) => [380 + (x - z) * 14.6, 48 + (x + z) * 7 - y * 13];
  function face(points, fill, shade) {
    ctx.beginPath();
    points.forEach(([x, y, z], i) => {
      const [a, b] = p(x, y, z);
      if (i) ctx.lineTo(a, b);
      else ctx.moveTo(a, b);
    });
    ctx.closePath();
    ctx.fillStyle = fill;
    ctx.fill();
    if (shade) {
      ctx.fillStyle = shade;
      ctx.fill();
    }
    ctx.strokeStyle = "rgba(58,71,48,.17)";
    ctx.lineWidth = 0.7;
    ctx.stroke();
  }
  for (const { x, y, z, m } of [...blocks.values()].sort(
    (a, b) => a.x + a.z + a.y - b.x - b.z - b.y || a.y - b.y,
  )) {
    const area =
      z < 12 ? (x < 12 ? "hall" : "courtyard") : x < 12 ? "garden" : "porch";
    const fill = zone === "all" || zone === area ? colors[m] : "#d7d8c7";
    if (!blocks.has([x, y, z + 1].join(",")))
      face(
        [
          [x, y, z + 1],
          [x + 1, y, z + 1],
          [x + 1, y + 1, z + 1],
          [x, y + 1, z + 1],
        ],
        fill,
        "#182c202b",
      );
    if (!blocks.has([x + 1, y, z].join(",")))
      face(
        [
          [x + 1, y, z],
          [x + 1, y, z + 1],
          [x + 1, y + 1, z + 1],
          [x + 1, y + 1, z],
        ],
        fill,
        "#182c2040",
      );
    if (!blocks.has([x, y + 1, z].join(",")))
      face(
        [
          [x, y + 1, z],
          [x + 1, y + 1, z],
          [x + 1, y + 1, z + 1],
          [x, y + 1, z + 1],
        ],
        fill,
      );
  }
}
