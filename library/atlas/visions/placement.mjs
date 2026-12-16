import {district} from "../atlas/district.mjs";

export const radiusM = district.radius;
export const spacingM = radiusM / 10;
const side = 21;

export function gridHeight(values, eastM, northM) {
  if (!Array.isArray(values) || values.length !== side * side) return null;
  const i = Math.round(eastM / spacingM), j = Math.round(-northM / spacingM);
  if (i*i + j*j > 100 || Math.abs(eastM - i*spacingM) > 1e-5 ||
      Math.abs(northM + j*spacingM) > 1e-5) return null;
  const height = values[(j + 10)*side + i + 10];
  return Number.isFinite(height) ? height : null;
}

export function sketchPoint(width, height, eastM, northM) {
  const scale = .32 * height / radiusM;
  return [width/2 + eastM * scale, height/2 - northM * scale];
}

export function usableCamera(transform) {
  const camera = transform?.camera, size = transform?.imageSize;
  return size?.[0] === 1200 && size[1] === 800 && camera &&
    [camera.centerX, camera.centerY, camera.pixelsPerMetre, camera.pitchDegrees].every(Number.isFinite) &&
    camera.pixelsPerMetre > 0 && camera.pitchDegrees > 0 && camera.pitchDegrees < 90;
}

export function platePoint(transform, node, width, height, eastM, northM, elevationM) {
  if (!usableCamera(transform) || ![node.elevationOriginM, node.verticalExaggeration, elevationM].every(Number.isFinite)) return null;
  const {camera, imageSize} = transform, pitch = camera.pitchDegrees * Math.PI / 180;
  const deltaH = (elevationM - node.elevationOriginM) * node.verticalExaggeration;
  const u = camera.centerX + camera.pixelsPerMetre * eastM;
  const v = camera.centerY + camera.pixelsPerMetre * (-northM * Math.sin(pitch) - deltaH * Math.cos(pitch));
  return [u * width / imageSize[0], v * height / imageSize[1]];
}

export function sameFootprint(node, radius, geo) {
  return node && geo && geo.nodeId === node.id && geo.datum === "WGS84" &&
    node.lat === geo.lat && node.lon === geo.lon && radius === geo.radiusMetres && node.surface === geo.surface;
}

export function surveyMatchesFrame(record, geo) {
  const survey = record?.survey;
  return record?.status === "elected" && record.networkId === geo.networkId &&
    sameFootprint(record.node, record.radiusMetres, geo) && survey?.nodeId === geo.nodeId &&
    survey.lat === geo.lat && survey.lon === geo.lon && Array.isArray(survey.values) &&
    survey.values.length === side*side && survey.values.some(Number.isFinite);
}
