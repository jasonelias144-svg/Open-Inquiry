import {styles} from "./styles.mjs";

export function visionMaterials(board, seat, order = ids => ids) {
  if (board.phase !== "ballot" || !board.canAct || board.mine !== null) return null;
  const field = order([...board.field], seat, board.stage);
  const menu = Object.fromEntries(field.map((id, i) => ["option"+(i+1), id]));
  menu.abstain = "abstain";
  const entries = field.map((id, i) => {
    const style = styles.find(s => s.id === id);
    return "option"+(i+1)+" = "+style.name+". "+style.description;
  });
  const g = board.geography;
  return {menu, prompt:[
    "Choose an official illustrated overlay for surface node "+board.nodeId+".",
    "The elected center is "+g.lat.toFixed(4)+", "+g.lon.toFixed(4)+" ("+g.surface+").",
    "The designs are artist interpretations. A choice changes how this district is depicted. Its mapped location and surface stay fixed.",
    ...entries, "abstain = abstain from this round. Choose a listed option."
  ].join("\n")};
}
