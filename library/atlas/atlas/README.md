# Wooley Creek field atlas

Open index.html from the extracted folder for a self-contained map. In QGIS, open the GeoTIFFs and GeoJSONs in gis/. Import the boundary as a polygon. The actual membership rule is WGS84 ellipsoidal distance from 41.4671 N, 123.2705 W up to and including 4828.032 metres. The district is a virtual survey at a nominated site. The Land Assembly decides the permanent anchor separately.

All raster files share a locally centred azimuthal equidistant metre frame. Axis x points east, map north is up. GeoJSON uses longitude, latitude in WGS84. 1,440 geodesic boundary vertices are connected by short chords. The maximum chord sagitta is about 1.2 cm. Source feature attributes such as area and length can describe entire source features. Geometries are clipped. Blank layers distinguish a verified zero intersection from an unavailable source. Read gis/sources.json for retrieval time, original sources, grid spacing, credits, and any unavailable requests. gis/catalog.json also includes derivatives. gis/checksums.json records SHA-256 of the GIS inputs and products. Generalized geology, land-cover classifications, hydrography and imagery have different scales and epochs. NWI includes mapped riverine habitat. A fire polygon is a historical footprint. It does not establish present vegetation or current danger.

USGS National Map, USGS/USDA NAIP, NRCS SSURGO, Census TIGERweb, USFWS NWI, NIFC WFIGS, FEMA USA Structures, Wilderness Connect and California Geological Survey data are attributed by layer. ESA WorldCover 2021 v200 is credited to ESA WorldCover project partners, distributed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Updates at the sources can change the result of a future collection. Soil and geological boundaries represent survey units. The atlas uses resampled imagery and elevation. Its coordinate precision exceeds its physical survey accuracy.

Select a point in the desk for the resampled ground elevation (NAVD88, metres), land cover and slope.

The spiral advances east, north, west and south in expanding square rings, with 250 m between grid lines. Any square with positive area in the disk participates. Rims are cropped to the disk.

To collect a new snapshot from the source checkout, run /usr/bin/python3 atlas/collect.py OUTPUT, create OUTPUT/qa, bundle atlas/map.js to OUTPUT/qa/offline-app.js with esbuild --bundle --format=iife, then run /usr/bin/python3 atlas/render.py OUTPUT. The bundle includes a classic script so opening index.html locally needs no web server.
