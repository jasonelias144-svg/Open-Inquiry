# Wayfarer geography, light and sound

Start with the [twelve illustrated districts](assets/visions/atlas.webp). These plates use the **Wooley Creek preview at 0°**. The later election used a different anchor and rotation. The preview's coordinates, heights and images belong together.

## Reproduce the preview offline

Run these commands from this directory using Node.js 24. The tests need no package installation, credentials or network.

```sh
node --test
node --input-type=module <<'JS'
import {district} from './atlas/district.mjs'
import {network, angleId} from './rotation/geometry.mjs'
import {routeGraph, itineraries} from './planet/routes.mjs'
const mesh = network(district, angleId(0))
console.table(mesh.nodes.map(({id, lat, lon, surface}) => ({id, lat, lon, surface})))
console.log(itineraries(routeGraph(mesh), 'A', 'P').map(p => p.stops.join(' → ')))
JS
```

The 32 tests include a release check in [preview.test.mjs](visions/preview.test.mjs). It rebuilds the 12 network positions, checks each surface, center and elevation range, and verifies 24 SHA-256 digests against the [manifest](assets/visions/manifest.json). The [survey](assets/visions/survey.json) contains 317 elevations per disk, 3,804 total. Each disk has radius 4,828.032 m. The images are preserved renders. The placement and overlay tools let you project new motifs onto them. The original plate illustrator is outside this subset.

The antipodal example lists ten shortest surface routes, a connection via the center and a direct diameter. The geometry tests independently enumerate ten ways to partition the network into four equal spherical regions. Tests use synthetic inputs to exercise voting, route changes, the directional compass, path traversal and audio synthesis.

## Source and data

- [Rotation](rotation/geometry.mjs) uses a derived land and lake mask from [Natural Earth 1:110m physical vectors](https://www.naturalearthdata.com/downloads/110m-physical-vectors/) in the public domain. To rebuild the mask, download the two archives named in `rotation/coasts.json` under `archives`, save as `land.zip` and `lakes.zip`, and run `python3 rotation/map_data.py DIRECTORY`. This requires GDAL's Python bindings. The script verifies both upstream hashes and overwrites the mask.
- [District relief](districts/model.mjs) and the preview plates use NOAA National Centers for Environmental Information [ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model), sampled at 15 arc-seconds and rounded to metres. Open Worlds supplied the illustrative structures. The matching terrain-only files end in `-terrain.webp`. The rehearsal file is a separate sample of the preview antipode. Calling `sample(node)` in [survey.mjs](districts/survey.mjs) makes fresh NOAA requests through curl.
- [The sky chart](sky/chart.mjs) uses 523 HYG v4.0 stellar records adapted from David Nash, Astronomy Nexus. The catalogue remains [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). See [provenance](sky/provenance.md) for the source revision, upstream digest, transformations and model limits. [Procedural scenery](scenery.js) retains its original CC0 dedication.
- [Music](music/score.mjs) accepts up to eight beats per part. For example, the instrument test renders `R D4:2 [F4,A4]` on eight instruments and checks the silent first beat. It uses the extracted note parser in [notes.mjs](music/notes.mjs). [Path audio](paths/output.mjs) has its own mono PCM renderer.

## Optional local builds

The 3D modules require Three.js. The room scale study can run locally in a WebGL browser. Install the pinned direct dependencies, build the script and open `atlas/room.html`.

```sh
npm install
./node_modules/.bin/esbuild atlas/room.js --bundle --format=iife --outfile=atlas/room-bundle.js
```

The detailed [Wooley Creek field atlas](atlas/README.md) uses a separate GIS collection. Its source page needs generated files. To create them, install GDAL with Python bindings and gdal_contour, PROJ, pyproj, NumPy, requests, Pillow, Matplotlib and DejaVu fonts. Use a clean working copy. Collection accesses external map services and rendering writes an asset index beside the source. Check `OUTPUT/data/sources.json` for failed layers before rendering.

```sh
python3 atlas/collect.py OUTPUT
mkdir -p OUTPUT/qa
./node_modules/.bin/esbuild atlas/map.js --bundle --format=iife --outfile=OUTPUT/qa/offline-app.js
python3 atlas/render.py OUTPUT
python3 atlas/verify.py OUTPUT
```

Extract `OUTPUT/view/Wooley-Creek-Atlas.zip` and open its index. Service availability and changed source layers can affect fresh builds. The offline tests do not exercise the optional GIS build or WebGL display.

This selection keeps reusable modules and fixtures. Hosted service calls, online links and deployment dependencies were removed from the adapted modules. The route model here handles the fixed graph. The sky uses the device clock. The map advances the survey locally. No live accounts, participant histories or hosted ballots are needed.
