"""Build the rev 5 extruder model as a GLB.

Frame (same as the v1 model): z along the auger axis, z = 0 at the inner face of
the gearbox back plate; y up, axis at y = 0, base top at y = -110; x across,
front edge of the base at x = -150. Units: mm.

Gearbox meshes are copied from the v1 model (the gearbox is unchanged).
Positions come from BUILD_GUIDE.md (rev 5 z table). Printed-part shapes
(auger case, hopper, MDF leg) are approximations: their CAD is not in the repo.
"""
import math, sys, json, base64
import numpy as np
import trimesh
from trimesh.creation import box, cylinder, annulus
from shapely.geometry import Polygon, box as sbox
from shapely.ops import unary_union

V1 = sys.argv[1]           # v1 extruder.json
OUT = sys.argv[2]          # output .glb
OUT_GROUPS = sys.argv[3]   # output groups.json

parts = {}
groups = {}


def add(name, mesh, group):
    parts[name] = mesh
    groups[name] = group


def zbox(x0, x1, y0, y1, z0, z1):
    b = box(extents=[x1 - x0, y1 - y0, z1 - z0])
    b.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    return b


def zcyl(r, z0, z1, x=0.0, y=0.0, sections=64):
    c = cylinder(radius=r, height=z1 - z0, sections=sections)
    c.apply_translation([x, y, (z0 + z1) / 2])
    return c


def ztube(ri, ro, z0, z1, sections=64):
    a = annulus(r_min=ri, r_max=ro, height=z1 - z0, sections=sections)
    a.apply_translation([0, 0, (z0 + z1) / 2])
    return a


def zhex(af, z0, z1, x=0.0, y=0.0):
    return zcyl(af / math.sqrt(3), z0, z1, x, y, sections=6)


def extrude_xy(poly, z0, z1):
    m = trimesh.creation.extrude_polygon(poly, z1 - z0)
    m.apply_translation([0, 0, z0])
    return m


def ycyl(r, y0, y1, x, z, sections=32):
    c = cylinder(radius=r, height=y1 - y0, sections=sections)
    c.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0]))
    c.apply_translation([x, (y0 + y1) / 2, z])
    return c


def sub(a, *bs):
    return trimesh.boolean.difference([a, *bs], engine="manifold")


def uni(*ms):
    return trimesh.boolean.union(list(ms), engine="manifold")


def tube_path(pts, r, sections=12):
    """Thin round wire along a polyline."""
    out = []
    for p, q in zip(pts[:-1], pts[1:]):
        p, q = np.array(p, float), np.array(q, float)
        seg = trimesh.creation.cylinder(radius=r, segment=[p, q], sections=sections)
        out.append(seg)
        out.append(trimesh.creation.icosphere(subdivisions=1, radius=r).apply_translation(q))
    return trimesh.util.concatenate(out)


# --- gearbox from v1 -------------------------------------------------------
d = json.load(open(V1))
v1 = trimesh.load(trimesh.util.wrap_as_stream(base64.b64decode(d["glb_b64"])), file_type="glb")
v1_groups = json.load(open(V1.replace("extruder.json", "groups.json")))
for n in v1.graph.nodes_geometry:
    g = v1_groups.get(n, "")
    if g.startswith("gb_"):
        T, geo = v1.graph[n]
        m = v1.geometry[geo].copy()
        m.apply_transform(T)
        add(n, m, g)

# --- base: 610 x 305 plywood, 18 mm ----------------------------------------
add("wood_base", zbox(-150, 155, -128, -110, -95, 515), "base")

# Tie-rod positions: 57 mm bolt circle, holes at 45 degrees
BC = 57 / 2
rods = [(BC * math.cos(a), BC * math.sin(a)) for a in np.radians([45, 135, 225, 315])]

# --- auger: hex 8-60, round shank 60-92, flight 92-268 ---------------------
hexs = zhex(11.11, 8, 60)
shank = zcyl(5.5, 60, 92)
core = zcyl(4.2, 92, 266)
tip = trimesh.creation.cone(radius=4.2, height=2.5, sections=48)
tip.apply_translation([0, 0, 266])
# helical flight: swept rectangle, OD 15.9, pitch 22, 2 mm thick
pitch, ro, ri, t = 22.0, 15.9 / 2, 4.0, 2.0
z0, z1 = 92.0, 268.0
n = int((z1 - z0) / pitch * 48)
verts, faces = [], []
for i in range(n + 1):
    zc = z0 + (z1 - z0) * i / n
    th = 2 * math.pi * (zc - z0) / pitch
    c, s = math.cos(th), math.sin(th)
    for r, dz in ((ri, -t / 2), (ro, -t / 2), (ro, t / 2), (ri, t / 2)):
        verts.append([r * c, r * s, min(max(zc + dz, z0), z1)])
for i in range(n):
    a, b = 4 * i, 4 * (i + 1)
    for k in range(4):
        k2 = (k + 1) % 4
        faces += [[a + k, b + k, b + k2], [a + k, b + k2, a + k2]]
faces += [[0, 2, 1], [0, 3, 2], [4 * n, 4 * n + 1, 4 * n + 2], [4 * n, 4 * n + 2, 4 * n + 3]]
flight = trimesh.Trimesh(verts, faces, process=True)
add("steel_auger", trimesh.util.concatenate([hexs, shank, core, tip, flight]), "auger")

# --- thrust stack ------------------------------------------------------------
# Floor flange #2: hub 52-62 (toward gearbox), plate 62-72
fl2 = uni(zcyl(16.5, 52, 62), zcyl(37.5, 62, 72))
fl2 = sub(fl2, zcyl(15.5, 51, 73), *[zcyl(3.55, 50, 75, x, y, 24) for x, y in rods])
add("black_flange2", fl2, "flange2")
add("steel_bearing", ztube(7.5, 14.0, 72, 81), "bearing")
add("steel_collar", ztube(5.5, 11.0, 81, 91), "collar")

# --- auger case (PAHT-CF), z 72-142 -----------------------------------------
body = Polygon([(-34, -30), (34, -30), (34, 30), (-34, 30)]).buffer(4, join_style=1)
ped = sbox(-24, -110, 24, -30)
foot = sbox(-44, -110, 44, -104)
case = extrude_xy(unary_union([body, ped, foot]), 72, 142)
boss = zbox(-29, 29, 30, 40, 98, 142)
case = uni(case, boss)
case = sub(case,
           zcyl(8.5, 70, 144),                       # auger bore
           zcyl(15.0, 70, 93),                       # bearing pocket
           zbox(-9, 9, 0, 45, 104, 136),             # 18 x 32 feed throat
           *[zcyl(3.4, 70, 144, x, y, 24) for x, y in rods],
           *[ycyl(2.2, -111, -103, sx * 36, sz, 16) for sx in (-1, 1) for sz in (82, 132)])
add("paht_case", case, "case")
for i, (sx, sz) in enumerate([(sx, sz) for sx in (-1, 1) for sz in (82, 132)]):
    add(f"steel_footscrew{i}", ycyl(4.0, -104, -102.5, sx * 36, sz, 16), "case")

# --- MDF block 70 x 70 x 12.7 plus leg to the base, z 142-154.7 -------------
mdf_poly = unary_union([sbox(-35, -35, 35, 35), sbox(-22, -110, 22, -35)])
mdf = extrude_xy(mdf_poly, 142, 154.7)
mdf = sub(mdf, zcyl(8.5, 140, 156), *[zcyl(3.4, 140, 156, x, y, 24) for x, y in rods])
add("mdf_block", mdf, "mdf")

# --- floor flange #1: plate 154.7-160.7, hub 160.7-174.7 ---------------------
fl1 = uni(zcyl(37.5, 154.7, 160.7), zcyl(16.5, 160.7, 174.7))
fl1 = sub(fl1, zcyl(10.7, 153, 176), *[zcyl(3.55, 153, 162, x, y, 24) for x, y in rods])
add("black_flange1", fl1, "flange1")

# --- tie rods with washers and nuts -----------------------------------------
hw = []
for x, y in rods:
    hw.append(zcyl(3.17, 56, 167.5, x, y, 16))
    for za, zb in ((60.5, 62), (160.7, 162.2)):
        hw.append(sub(zcyl(6.5, za, zb, x, y, 24), zcyl(3.4, za - 1, zb + 1, x, y, 16)))
    hw.append(zhex(11.1, 55, 60.5, x, y))
    hw.append(zhex(11.1, 162.2, 167.7, x, y))
add("steel_tierods", trimesh.util.concatenate(hw), "tierods")

# --- barrel: 1/2 in nipple and coupling -------------------------------------
add("black_nipple", ztube(7.9, 10.67, 160.7, 262.3), "nipple")
coup = uni(ztube(10.67, 13.75, 249, 285), ztube(10.67, 14.6, 249, 252.5), ztube(10.67, 14.6, 281.5, 285))
add("black_coupling", coup, "coupling")

# --- heater: mica + 17 turns nichrome + furnace cement over z 252-282 ---------
add("cement_heater", ztube(13.8, 17.0, 253, 281), "heater")
# coil tails down to two screw terminals on the base
term_z = (258, 276)
tails = [tube_path([(-14, -6, z), (-24, -12, z), (-40, -60, z), (-40, -100, z)], 0.6) for z in term_z]
add("nichrome_tails", trimesh.util.concatenate(tails), "heater")
add("black_terminals", trimesh.util.concatenate(
    [zbox(-48, -32, -110, -98, z - 6, z + 6) for z in term_z]), "heater")
# thermal fuse on top of the cement, leads along the axis
fuse = zcyl(2.0, 262, 272, 0, 18.6, 16)
add("steel_fuse", uni(fuse, zcyl(0.4, 256, 278, 0, 18.6, 8)), "heater")
# thermocouple: hose clamp on the nipple at z 241-246, probe on top
add("steel_tcclamp", ztube(10.7, 11.8, 241, 246), "thermocouple")
add("steel_tcprobe", ycyl(3.0, 10.6, 30, 0, 243.5, 16), "thermocouple")
add("black_tclead", tube_path([(0, 30, 243.5), (0, 38, 243.5), (-28, 30, 232), (-62, -20, 214), (-62, -102, 214)], 1.2), "thermocouple")
add("black_max6675", zbox(-75, -49, -110, -102, 200, 228), "thermocouple")

# --- die: 1/2 NPT brass hex plug, hex 7/8 in AF, 1.75 mm hole ---------------
plug = uni(zcyl(10.5, 272, 285, sections=48), zhex(22.2, 285, 297))
plug = sub(plug, zcyl(0.875, 268, 300, sections=16), zcyl(6.0, 271, 290, sections=32))
add("brass_plug", plug, "die")

# --- filament leaving the die ------------------------------------------------
fpts = []
for i in range(40):
    s = i / 39
    fpts.append((0, -105 * s ** 2.2, 297 + 200 * s))
add("white_filament", tube_path(fpts, 0.875, 10), "filament")

# --- hopper over the throat (PETG/PLA), shape per sheet 5 -------------------
def frustum(x0, z0, x1, z1, ya, yb, zc):
    a = zbox(-x0 / 2, x0 / 2, ya, ya + 0.01, zc - z0 / 2, zc + z0 / 2)
    b = zbox(-x1 / 2, x1 / 2, yb - 0.01, yb, zc - z1 / 2, zc + z1 / 2)
    return trimesh.convex.convex_hull(trimesh.util.concatenate([a, b]))

zc, yb, H = 120.0, 44.0, 85.0
wall = 1.6
outer = frustum(18 + 2 * wall, 32 + 2 * wall, 90 + 2 * wall, 100 + 2 * wall, yb, yb + H, zc)
inner = frustum(18, 32, 90, 100, yb - 0.5, yb + H + 0.5, zc)
shell = sub(outer, inner)
flange = sub(zbox(-28, 28, 40, 44, 100, 140), zbox(-9, 9, 39, 45, 104, 136),
             *[ycyl(1.8, 39, 45, 0, z, 16) for z in (101.8, 138.2)])
lip = sub(zbox(-46.6 - 3, 46.6 + 3, yb + H - 3, yb + H, zc - 51.6 - 3, zc + 51.6 + 3),
          zbox(-45.4, 45.4, yb + H - 4, yb + H + 1, zc - 50.4, zc + 50.4))
add("pla_hopper", uni(shell, flange), "hopper")
add("steel_hopperscrews", trimesh.util.concatenate([ycyl(3.0, 44, 46, 0, z, 16) for z in (101.8, 138.2)]), "hopper")

# --- export ------------------------------------------------------------------
scene = trimesh.Scene()
for k, m in parts.items():
    scene.add_geometry(m, node_name=k, geom_name=k)
scene.export(OUT)
json.dump(groups, open(OUT_GROUPS, "w"))
print("parts", len(parts), "bounds", np.round(scene.bounds, 1).tolist())
