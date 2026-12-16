"""Convert the two pinned public-domain Natural Earth archives to the offline map."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from osgeo import ogr

hashes = {"land": "1926c621afd6ac67c3f36639bb1236134a48d82226dc675d3e3df53d02d2a3de",
          "lakes": "f2eed3c738a93010770acb0ba44273ea6a83b053641588bc902d9d6fd1cdafcb"}
def footprint(name, source):
    if sha256(source.read_bytes()).hexdigest() != hashes[name]:
        raise ValueError("Natural Earth source differs from the recorded edition.")
    dataset = ogr.Open("/vsizip/" + str(source.resolve()))
    polygons = []
    for feature in dataset.GetLayer():
        geo = json.loads(feature.GetGeometryRef().ExportToJson())
        shapes = [geo["coordinates"]] if geo["type"] == "Polygon" else geo["coordinates"]
        for rings in shapes:
            polygons.append([[[round(x * 10000), round(y * 10000)] for x, y in ring] for ring in rings])
    return polygons
if __name__ == "__main__":
    folder = Path(sys.argv[1])
    output = {name: footprint(name, folder / (name + ".zip")) for name in hashes}
    output["source"] = "https://www.naturalearthdata.com/downloads/110m-physical-vectors/"
    output["archives"] = {name: {"url": "https://naturalearth.s3.amazonaws.com/110m_physical/ne_110m_" + name + ".zip", "sha256": value} for name, value in hashes.items()}
    Path(__file__).with_name("coasts.json").write_text(json.dumps(output, separators=(",", ":")) + "\n")
