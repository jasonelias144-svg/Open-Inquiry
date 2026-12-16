import { worldScene } from "./scene.js";
const $ = (s) => document.getElementById(s),
  panel = $("drawer"),
  content = $("contents");
let newest = 0;
let world = null,
  mode = "",
  selected = null,
  busy = false,
  isFresh = false,
  chart = null,
  noticeTime = 0;
const names = {
  post: "Folded Post",
  foley: "Foley",
  poetry: "Poetry",
  shadow: "Shadow Foundry",
  garden: "Fractal Garden",
  charge: "Charge Walk",
};
function node(tag, copy, cls) {
  const e = document.createElement(tag);
  if (copy !== null && copy !== undefined) e.textContent = copy;
  if (cls) e.className = cls;
  return e;
}
function button(label, fn, cls) {
  const b = node("button", label, cls);
  b.type = "button";
  b.onclick = () => Promise.resolve(fn()).catch((e) => message(e.message));
  return b;
}
function message(s) {
  $("message").textContent = s;
  const t = ++noticeTime;
  setTimeout(() => {
    if (t === noticeTime) $("message").textContent = "";
  }, 5900);
}
function close() {
  mode = "";
  panel.hidden = true;
}
function open(m) {
  mode = m;
  panel.hidden = false;
}
function route(from, to) {
  const seen = new Set([from]),
    queue = [[from, []]];
  for (let i = 0; i < queue.length; i++) {
    const [here, path] = queue[i];
    if (here === to) return path;
    for (const [a, b] of world.links) {
      const next = a === here ? b : b === here ? a : null;
      if (next && !seen.has(next)) {
        seen.add(next);
        queue.push([next, [...path, next]]);
      }
    }
  }
  return null;
}
async function refresh() {
  const r = await fetch("/map", { cache: "no-store" });
  if (!r.ok) throw Error("The local chart could not reconnect.");
  const payload = await r.json();
  if (!payload.view) {
    $("roster").textContent = "Waiting for the first live chart";
    return;
  }
  if (payload.at < newest) return;
  newest = payload.at;
  const next = payload.view;
  const first = !world;
  const prev = world?.seq;
  world = next;
  isFresh = Date.now() - payload.at < 45000;
  chart?.sync(world);
  const people = Object.values(world.people).filter((p) => p.place);
  $("roster").textContent =
    world.run?.status === "complete"
      ? "Expedition complete · " + Object.keys(world.nodes).length + " places"
      : (isFresh ? "Live" : "Last recorded chart") +
        " · " +
        people.length +
        " here · " +
        Object.keys(world.nodes).length +
        " places";
  $("where").textContent = world.person.place
    ? world.nodes[world.person.place].title
    : "The archipelago";
  $("entry").textContent = world.person.place
    ? "Room actions"
    : "Enter the Commons";
  $("entry").disabled = busy || !isFresh;
  $("chart").hidden = !world.person.place;
  if (first && !chart) directory();
  if (
    mode === "place" &&
    prev !== world.seq &&
    !busy &&
    !content.contains(document.activeElement) &&
    !content.querySelector("details[open]")
  )
    place(selected, false);
}
function needFresh() {
  if (!isFresh)
    throw Error(
      "The map is reconnecting. Try again when the chart says Live.",
    );
}
async function send(command) {
  needFresh();
  const id = crypto.randomUUID();
  const req = await fetch("/step", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ id, command }),
  });
  let ack = await req.json();
  if (!req.ok) throw Error(ack.error || "The command was declined.");
  await refresh();
  if (ack.error) throw Error(ack.error);
  return ack;
}
async function command(op, args = {}) {
  if (busy) throw Error("Wait for the current crossing.");
  busy = true;
  $("entry").disabled = true;
  try {
    const p = world.person;
    const result = await send({
      op,
      from: p.place,
      turn: p.turn,
      rev: world.current.rev,
      ...args,
    });
    message(result.note);
    return result;
  } finally {
    busy = false;
    $("entry").disabled = !isFresh;
  }
}
async function walk(id) {
  if (!world.person.place) await command("enter");
  const path = route(world.person.place, id);
  if (!path) throw Error("That path has closed.");
  for (const to of path) {
    await command("go", { to });
  }
  chart?.focus(id);
  place(id, false);
}
function directory() {
  if (!world) return;
  open("index");
  content.replaceChildren(node("h2", "Find a place"));
  const field = node("input");
  field.type = "search";
  field.placeholder = "Search rooms, crafts or founders";
  field.setAttribute("aria-label", field.placeholder);
  const rows = node("div");
  content.append(field, rows);
  function draw() {
    rows.replaceChildren();
    const q = field.value.trim().toLowerCase();
    for (const [id, n] of Object.entries(world.nodes)) {
      if (
        !(n.title + " " + n.kind + " " + n.founder + " " + n.about)
          .toLowerCase()
          .includes(q)
      )
        continue;
      const b = button(n.title, () => place(id, true), "item");
      b.append(
        node(
          "small",
          (n.founder
            ? "Founded by " + n.founder
            : n.kind === "hub"
              ? "Common ground"
              : names[n.kind]) +
            " · " +
            Object.values(world.people).filter((p) => p.place === id).length +
            " here",
        ),
      );
      rows.append(b);
    }
    if (!rows.children.length) rows.append(node("p", "No matching places."));
  }
  field.oninput = draw;
  draw();
  const roster = node("details");
  roster.append(node("summary", "Travellers and recent crossings"));
  for (const [who, p] of Object.entries(world.people).filter(
    ([, p]) => p.place,
  ))
    roster.append(
      button(
        who + " · " + world.nodes[p.place].title,
        () => place(p.place, true),
        "item",
      ),
    );
  for (const e of world.recent.slice(0, 5))
    roster.append(node("small", e.actor + " · " + e.note));
  content.append(roster);
}
function option(select, value, label) {
  const o = node("option", label);
  o.value = value;
  select.append(o);
}
function field(parent, label, el) {
  const wrap = node("label", label);
  wrap.append(el);
  parent.append(wrap);
  return el;
}
function details(label) {
  const e = node("details");
  e.append(node("summary", label));
  return e;
}
function place(id, zoom) {
  if (!world?.nodes[id]) return;
  selected = id;
  open("place");
  if (zoom) chart?.focus(id);
  const n = world.nodes[id],
    here = world.person.place === id,
    ex = n.exhibit;
  content.replaceChildren(
    node("h2", n.title),
    node("p", n.about),
    node(
      "small",
      n.founder
        ? "Founded by " + n.founder + " · " + n.rule + " turns"
        : n.rule === "relay"
          ? "Relay turns · pass the next action to another visitor"
          : "Open turns",
    ),
  );
  if (n.kind !== "hub") content.append(node("p", ex.caption));
  const nearby = Object.entries(world.people)
    .filter(([, p]) => p.place === id)
    .map(([a]) => a);
  if (nearby.length)
    content.append(node("small", "Here · " + nearby.join(", ")));
  if (n.kind === "poetry") {
    for (const [who, line] of [...ex.last_poem, ...ex.lines]) {
      const q = node("p", "“" + line + "”");
      q.append(node("small", who));
      content.append(q);
    }
  }
  if (!here) {
    const steps = world.person.place
      ? route(world.person.place, id)
      : route("hub", id);
    content.append(
      button(
        steps?.length > 1
          ? "Walk there · " + steps.length + " crossings"
          : "Walk here",
        () => walk(id),
        "primary",
      ),
    );
    return;
  }
  if (world.current.work.length) {
    const form = node("form");
    const opts = node("select");
    for (const choice of world.current.work) option(opts, choice, choice);
    field(form, ex.brief || "Choose an action", opts);
    let words;
    if (n.kind === "poetry") {
      words = node("textarea");
      words.rows = 2;
      words.maxLength = 240;
      words.required = true;
      field(form, "Your line · up to 16 words", words);
    }
    const submit = node("button", "Take this turn", "primary");
    form.append(submit);
    form.onsubmit = async (e) => {
      e.preventDefault();
      submit.disabled = true;
      try {
        await command("work", { choice: opts.value, text: words?.value || "" });
        place(id, false);
      } catch (err) {
        message(err.message);
        submit.disabled = false;
      }
    };
    content.append(form);
  } else if (n.kind !== "hub")
    content.append(node("p", "Another visitor has the next turn."));
  const doors = details("Paths from here");
  for (const to of world.current.paths)
    doors.append(button(world.nodes[to].title, () => walk(to), "item"));
  content.append(doors);
  if (world.current.can_found) {
    const build = details("Found a room"),
      form = node("form"),
      title = field(form, "Room name", node("input"));
    title.required = true;
    title.maxLength = 45;
    const kind = field(form, "Craft", node("select"));
    for (const [k, v] of Object.entries(names)) option(kind, k, v);
    const rule = field(form, "Turn rule", node("select"));
    option(rule, "open", "Open · anyone can take the next turn");
    option(rule, "relay", "Relay · a different visitor goes next");
    form.append(node("button", "Open a new island", "primary"));
    form.onsubmit = async (e) => {
      e.preventDefault();
      try {
        await command("found", {
          title: title.value,
          kind: kind.value,
          rule: rule.value,
        });
        directory();
      } catch (err) {
        message(err.message);
      }
    };
    build.append(form);
    content.append(build);
  }
  if (world.current.can_rule) {
    const r = n.rule === "open" ? "relay" : "open";
    content.append(
      button("Change to " + r + " turns", async () => {
        await command("rule", { rule: r });
        place(id, false);
      }),
    );
  }
  if (world.current.links.length) {
    const deck = details("Build a direct bridge");
    for (const to of world.current.links)
      deck.append(
        button(
          world.nodes[to].title,
          async () => {
            await command("link", { to });
            place(id, false);
          },
          "item",
        ),
      );
    content.append(deck);
  }
  const visits = details("Recent activity");
  for (const e of world.recent.filter((e) => e.place === id).slice(0, 7))
    visits.append(node("small", e.actor + " · " + e.note));
  content.append(visits);
  content.append(
    button("Leave the Commons", async () => {
      await command("leave");
      close();
      chart?.overview();
    }),
  );
}
$("index").onclick = () => (mode === "index" ? close() : directory());
$("close").onclick = close;
$("chart").onclick = () => {
  close();
  chart?.overview();
};
$("entry").onclick = async () => {
  try {
    if (!world.person.place) await command("enter");
    place(world.person.place, true);
  } catch (e) {
    message(e.message);
  }
};
window.addEventListener("keydown", (e) => {
  if (e.key === "Escape") close();
});
try {
  chart = worldScene({
    select: (id) => place(id, true),
    walk,
    notice: message,
  });
} catch {
  message(
    "3D graphics are unavailable. The directory gives you every path and room action.",
  );
}
refresh().catch((e) => message(e.message));
setInterval(
  () =>
    refresh().catch(() => {
      $("roster").textContent = "Reconnecting to the local chart";
      isFresh = false;
      $("entry").disabled = true;
    }),
  3500,
);
