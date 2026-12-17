# Rev 5 renders

Rebuilds `docs/img/rev5_hero.jpg`, `rev5_cut.jpg` and `rev5_close.jpg`.

1. `pip install trimesh manifold3d shapely mapbox_earcut playwright` and, in this folder, `npm install three@0.160.0`.
2. `python3 build_rev5_model.py ../../docs/model/extruder.json rev5.glb rev5_groups.json` builds the model. The gearbox comes from the v1 model; everything else is placed from the z table in BUILD_GUIDE.md.
3. `python3 -m http.server 8765` in this folder, then `python3 shoot.py <path to Chrome> ../../docs/img`.

The auger case, hopper and MDF leg are approximations. Replace them with exported STLs when the printed-part CAD is added.
