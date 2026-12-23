"""
CAN / ESP32 wire-channel carrier board, rev 2 (20 AWG)
Composite filament extruder (Lyman V6 hybrid), controller electronics.

Builds:  out/can_esp32_carrier.step / .stl   (the board)
         out/fit_coupon.step / .stl          (test print: header spacing + channel width)
Prints:  narrowest wall between nets, and the wire cut list

Assumptions (change the parameters below if your parts differ):
  - ESP32: DOIT DevKit V1, 30-pin, headers soldered pins-down, 2.54 mm pitch.
    Row spacing ROW_SPACING_MM = 25.4 (1.0 in). Some clones use 22.86 (0.9 in):
    print the coupon first.
  - DOIT pin order, top view, antenna up / USB down:
      left : EN VP VN D34 D35 D32 D33 D25 D26 D27 D14 D12 D13 GND VIN
      right: D23 D22 TX0 RX0 D21 D19 D18 D5 TX2 RX2 D4 D2 D15 GND 3V3
  - SN65HVD230 module: 4-PIN 2.54 mm header, mounted header-down. Header order
    top-to-bottom on this board: CRX, CTX, GND, 3V3.
    A CJMCU-230 has a 6-pin header (adds CANH, CANL) and does NOT fit rev 2.
  - Wire: 20 AWG solid-core hookup wire, ~1.8 mm insulated OD, 0.81 mm copper.
  - Units: mm. Board bottom face at z = 0, top face at z = BOARD_T_MM.
    Print top face DOWN on the plate: channels face up, no supports.

Routing rule for 20 AWG: a 2.1 mm channel cannot run beside another at the
2.54 mm pin pitch, so no two neighbouring pins are approached from the same side.
"""
import math
import os
import cadquery as cq
from shapely.geometry import LineString
from shapely.ops import unary_union

# ---------------- parameters ----------------
PITCH_MM = 2.54
ROW_SPACING_MM = 25.4          # ESP32 left row to right row
BOARD_T_MM = 4.2               # total plate thickness
CHANNEL_W_MM = 2.1             # wire channel width for 20 AWG (coupon tests 1.9-2.5)
CHANNEL_D_MM = 2.4             # channel depth from the bottom face (roof = 1.8)
TRENCH_W_MM = 4.5              # solder trench under each header row
TRENCH_D_MM = 2.6              # trench depth (roof = 1.6, pins stick out ~4.4)
PIN_SLOT_W_MM = 1.6            # through-slot for a header row (0.64 mm square pins)
BEND_R_MM = 2.0                # channel centerline bend radius
BOSS_H_MM = 6.0                # standoff height below the board
BOSS_OD_MM = 7.0
M3_CLEAR_MM = 3.3
ENGRAVE_MM = 0.4
STRIP_MM = 5.0                 # bare copper to hook around each header pin
LEAD_OUT_MM = 100.0            # free length past the board edge for the 5 V input pair

S = ROW_SPACING_MM
H = S + 11.0                   # x of transceiver header


def y(i):                      # y of ESP32 pin i (0 = antenna end)
    return -PITCH_MM * i


X0, X1 = -10.5, H + 28.0       # board extents
Y0, Y1 = -47.0, 13.0
USB_NOTCH = (S / 2 - 5.5, S / 2 + 5.5, -38.5)   # x_min, x_max, y_top


# ---------------- helpers ----------------
def filleted_polyline(pts, r):
    """Replace each interior corner of a polyline by a circular arc of radius r."""
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        v1 = (a[0] - b[0], a[1] - b[1]); v2 = (c[0] - b[0], c[1] - b[1])
        l1, l2 = math.hypot(*v1), math.hypot(*v2)
        u1 = (v1[0] / l1, v1[1] / l1); u2 = (v2[0] / l2, v2[1] / l2)
        ang = math.acos(max(-1.0, min(1.0, u1[0] * u2[0] + u1[1] * u2[1])))
        if ang > math.pi - 1e-6:
            out.append(b); continue
        d = r / math.tan(ang / 2)
        if d > min(l1, l2) + 1e-6:
            raise ValueError(f"bend radius {r} too big at corner {b}")
        p1 = (b[0] + u1[0] * d, b[1] + u1[1] * d)
        p2 = (b[0] + u2[0] * d, b[1] + u2[1] * d)
        bis = (u1[0] + u2[0], u1[1] + u2[1]); bl = math.hypot(*bis)
        hh = r / math.sin(ang / 2)
        ctr = (b[0] + bis[0] / bl * hh, b[1] + bis[1] / bl * hh)
        a1 = math.atan2(p1[1] - ctr[1], p1[0] - ctr[0])
        a2 = math.atan2(p2[1] - ctr[1], p2[0] - ctr[0])
        da = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
        for k in range(13):
            t = a1 + da * k / 12
            out.append((ctr[0] + r * math.cos(t), ctr[1] + r * math.sin(t)))
    out.append(pts[-1])
    return out


def poly_solid(poly, z0, z1):
    pts = list(poly.exterior.coords)[:-1]
    return (cq.Workplane("XY").workplane(offset=z0)
            .polyline(pts).close().extrude(z1 - z0))


def channel_shapes(paths, w):
    return [LineString(filleted_polyline(p, BEND_R_MM)).buffer(w / 2, cap_style=2, join_style=1)
            for p in paths]


def channel_cut(paths, w, d):
    u = unary_union(channel_shapes(paths, w))
    geoms = u.geoms if hasattr(u, "geoms") else [u]
    solid = None
    for g in geoms:
        s = poly_solid(g, -0.01, d)
        solid = s if solid is None else solid.union(s)
    return solid


def text_bottom(txt, x, yc, h):
    """Engraved text on the bottom face, reading correctly when viewed from below."""
    pl = cq.Plane(origin=(x, yc, 0), xDir=(-1, 0, 0), normal=(0, 0, -1))
    return cq.Workplane(pl).text(txt, h, -ENGRAVE_MM - 0.01, combine=False,
                                 halign="center", valign="center", kind="bold")


def text_top(txt, x, yc, h):
    pl = cq.Plane(origin=(x, yc, BOARD_T_MM), xDir=(1, 0, 0), normal=(0, 0, 1))
    return cq.Workplane(pl).text(txt, h, -ENGRAVE_MM - 0.01, combine=False,
                                 halign="center", valign="center", kind="bold")


def box(xa, xb, ya, yb, za, zb):
    return (cq.Workplane("XY").box(xb - xa, yb - ya, zb - za, centered=False)
            .translate((xa, ya, za)))


def header_row(x, i0, n):
    """Pin slot + solder trench for n pins starting at ESP-grid index i0."""
    ytop, ybot = y(i0), y(i0 + n - 1)
    slot = box(x - PIN_SLOT_W_MM / 2, x + PIN_SLOT_W_MM / 2,
               ybot - PIN_SLOT_W_MM / 2, ytop + PIN_SLOT_W_MM / 2, -0.01, BOARD_T_MM + 0.01)
    trench = box(x - TRENCH_W_MM / 2, x + TRENCH_W_MM / 2,
                 ybot - 1.8, ytop + 1.8, -0.01, TRENCH_D_MM)
    return slot.union(trench)


# ---------------- routing ----------------
LANE_L = S + 5.0               # left-side lane for CTX / 3V3
LANE_R = H + 5.0               # right-side lane for CRX / GND
GND_IN = S - 4.5               # lane under the ESP for the right-row GND
GND_LOW = -39.6                # bottom run of the right-row GND
LGND_IN = 4.5                  # lane under the ESP for the left-row GND
LGND_LOW = -41.0               # bottom run of the left-row GND

PATHS = {
    "D22>CRX": [(S + 1, y(1)), (LANE_R, y(1)), (LANE_R, y(5)), (H + 1, y(5))],
    "D21>CTX": [(S + 1, y(4)), (LANE_L, y(4)), (LANE_L, y(6)), (H - 1, y(6))],
    "3V3>3V3": [(S + 1, y(14)), (LANE_L, y(14)), (LANE_L, y(8)), (H - 1, y(8))],
    "GND>GND": [(S - 1, y(13)), (GND_IN, y(13)), (GND_IN, GND_LOW),
                (LANE_R, GND_LOW), (LANE_R, y(7)), (H + 1, y(7))],
    "VIN>edge": [(-1, y(14)), (X0 - 1, y(14))],
    "GNDL>edge": [(1, y(13)), (LGND_IN, y(13)), (LGND_IN, LGND_LOW), (X0 - 1, LGND_LOW)],
}


def check_clearance(min_wall=0.8):
    """Every pair of different nets must keep >= min_wall of plastic between them."""
    shapes = dict(zip(PATHS, channel_shapes(PATHS.values(), CHANNEL_W_MM)))
    names = list(shapes); worst = (99, None)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            d = shapes[names[i]].distance(shapes[names[j]])
            worst = min(worst, (d, (names[i], names[j])))
    print(f"narrowest wall between nets: {worst[0]:.2f} mm ({worst[1][0]} / {worst[1][1]})")
    assert worst[0] >= min_wall, "channels too close"


def cut_list():
    """Wire length = path length + stripped end(s), rounded up to 5 mm."""
    for name, pts in PATHS.items():
        run = LineString(filleted_polyline(pts, BEND_R_MM)).length
        extra = STRIP_MM + (LEAD_OUT_MM if name.endswith("edge") else STRIP_MM)
        print(f"  {name:10s} path {run:6.1f} mm   cut {5 * math.ceil((run + extra) / 5):4d} mm")


# ---------------- board ----------------
def build_board():
    b = box(X0, X1, Y0, Y1, 0, BOARD_T_MM).edges("|Z").fillet(3.0)
    b = b.cut(box(USB_NOTCH[0], USB_NOTCH[1], Y0 - 1, USB_NOTCH[2], -1, BOARD_T_MM + 1))

    b = b.cut(header_row(0.0, 0, 15))
    b = b.cut(header_row(S, 0, 15))
    b = b.cut(header_row(H, 5, 4))            # transceiver at ESP-grid rows 5..8

    b = b.cut(channel_cut(list(PATHS.values()), CHANNEL_W_MM, CHANNEL_D_MM))

    # zip-tie slots: power pair (left edge), CAN pair (right edge, top side)
    for (cx, cy) in [(-7.5, y(14) + 3.6), (-7.5, LGND_LOW - 3.0),
                     (X1 - 5.0, y(6.5) + 6.0), (X1 - 5.0, y(6.5) - 6.0)]:
        b = b.cut(box(cx - 2.0, cx + 2.0, cy - 0.8, cy + 0.8, -1, BOARD_T_MM + 1))

    # M3 standoffs on the underside
    for hx, hy in [(-5.0, 8.0), (-5.0, -20.0), (X1 - 5.0, 8.0), (X1 - 5.0, -40.0)]:
        boss = cq.Workplane("XY").workplane(offset=-BOSS_H_MM).center(hx, hy) \
            .circle(BOSS_OD_MM / 2).extrude(BOSS_H_MM + 0.5)
        b = b.union(boss)
        b = b.cut(cq.Workplane("XY").workplane(offset=-BOSS_H_MM - 1).center(hx, hy)
                  .circle(M3_CLEAR_MM / 2).extrude(BOSS_H_MM + BOARD_T_MM + 2))

    # labels, underside (wiring side)
    for t, tx, ty in [("D22", S - 4.6, y(1)), ("D21", S - 4.6, y(4)),
                      ("3V3", S + 9.3, y(11.5)), ("GND", S + 9.3, -36.6),
                      ("GND", 8.6, y(12.8)), ("VIN", 8.6, y(14.2)),
                      ("5V IN", -5.0, -38.3)]:
        b = b.cut(text_bottom(t, tx, ty, 1.8))
    for k, t in enumerate(["D22 > CRX", "D21 > CTX", "GND > GND", "3V3 > 3V3"]):
        b = b.cut(text_bottom(t, H + 13.0, -6.5 - 3.6 * k, 1.9))
    b = b.cut(text_bottom("CAN-ESP32 r2", H + 15.0, -27.5, 2.0))
    b = b.cut(text_bottom("20AWG TX21 RX22", H + 15.0, -31.5, 1.6))

    # labels, top (placement)
    b = b.cut(text_top("ESP32", S / 2, 4.0, 2.8))
    b = b.cut(text_top("USB", S / 2, -36.0, 2.4))
    b = b.cut(text_top("SN65HVD230", H + 13.0, y(3), 2.4))
    b = b.cut(text_top("CANH/CANL", H + 13.0, y(10.5), 2.2))
    return b


# ---------------- fit coupon ----------------
def build_coupon():
    c = box(-6, 34, -41, 6, 0, BOARD_T_MM).edges("|Z").fillet(2.0)
    c = c.cut(header_row(0.0, 0, 15))
    c = c.cut(header_row(22.86, 0, 15))
    c = c.cut(header_row(25.4, 0, 15))
    c = c.cut(text_top("0.9", 22.86 - 2.6, 3.6, 2.2))
    c = c.cut(text_top("1.0", 25.4 + 3.4, 3.6, 2.2))
    for k, w in enumerate((1.9, 2.1, 2.3, 2.5)):   # channel-width grooves, underside
        yy = -8.0 - 7.0 * k
        c = c.cut(box(4.0, 19.0, yy - w / 2, yy + w / 2, -0.01, CHANNEL_D_MM))
        c = c.cut(text_bottom(f"{w}", 11.5, yy - 3.0, 1.8))
    return c


if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    check_clearance()
    print("wire cut list:")
    cut_list()
    for part, name in ((build_board(), "can_esp32_carrier"), (build_coupon(), "fit_coupon")):
        cq.exporters.export(part, f"out/{name}.step")
        flipped = part.rotate((0, 0, 0), (1, 0, 0), 180)      # STL is print-ready: channels up
        cq.exporters.export(flipped, f"out/{name}.stl", tolerance=0.02, angularTolerance=0.1)
        bb = part.val().BoundingBox()
        print(f"{name}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
