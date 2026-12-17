# Brainstorm Log

Ideas I've considered for this extruder, including the ones I dropped, and why. Final decisions go in the [README's Design Decisions table](README.md#design-decisions). This file keeps the reasoning behind each idea, including the rejected ones.

Status key: **Adopted** (part of the plan), **Backup** (fallback if the plan fails), **Considering** (open), **Rejected** (dropped, with the reason).

Numbers marked "est." are hand calculations, not measurements. Drawings for the heater and the motor test wiring are in [Drawings](#drawings) at the end.

## Summary

| Idea | Area | Status |
|---|---|---|
| [Vertical ("top-down") layout](#vertical-top-down-layout) | Frame | Rejected for v1 |
| [Rev 5 barrel end](#decided-rev-5-barrel-end) | Frame | Adopted |
| [Swappable M6 nozzles in the die](#swappable-m6-nozzles-in-the-die) | Die | Considering |
| [Printed drill and tap guide for the cap](#printed-drill-and-tap-guide) | Die | Considering |
| [Buying a pre-made M6 adapter stack](#buying-a-pre-made-m6-adapter-stack) | Die | Rejected |
| [Rockwool insulation and cover](#rockwool-insulation-and-cover) | Heater | Considering |
| [Custom 24 V band heater](#custom-24-v-band-heater) | Heater | Dropped (never shipped) |
| [Nichrome wire wrap](#nichrome-wire-wrap) | Heater | Adopted (not built yet) |
| [Cartridge heaters in a split aluminum block](#cartridge-heaters-in-a-split-aluminum-block) | Heater | Backup |
| [MK8 printer heater blocks strapped to the barrel](#mk8-printer-heater-blocks) | Heater | Backup (cheaper) |
| [Cartridges C-clamped straight to the barrel](#cartridges-c-clamped-to-the-barrel) | Heater | Rejected |
| [Aluminum foil instead of a solid block](#aluminum-foil-block) | Heater | Rejected |
| [Copper wire instead of nichrome](#copper-wire-heater) | Heater | Rejected |
| [Mica-insulated heater wire](#mica-insulated-heater-wire) | Heater | Leads only |
| [Silicone strip heater](#other-heaters) | Heater | Rejected |
| [Stock 120/230 V band heater](#other-heaters) | Heater | Rejected |
| [Hopper sizing: about 600 cm³ pyramid](#hopper-size) | Feed | Considering |

## Frame

### Vertical (top-down) layout

**Idea:** Stand the machine up so the motors are on top, the barrel points down, and the filament comes straight out the bottom.

**Status:** Rejected for v1. Revisit if the horizontal machine makes oval filament.

- **For:** The filament hangs straight while it's soft and touches nothing, which can make it rounder. It also takes up less bench space.
- **Against:** Hot air from the heater would rise straight up the barrel into the feed throat. PLA pellets soften around 60 °C, so they could stick and block the feed. The PLA prototype gearbox would sit in that same hot air.
- **Against:** The plywood base, floor flanges, and tie rods are all laid out for a horizontal machine. Going vertical means a top-heavy tower, and I run this outdoors in wind.
- **Neutral:** The thrust bearing carries the back-pressure either way.
- **Plan instead:** Run horizontally, measure diameter and ovality along the strand, and fix any ovality at the exit first (a guide and steady pulling).

## Die

### Swappable M6 nozzles in the die

**Idea:** Copy the ARTME 3D nozzle assembly. Tap the brass die M6×1 and screw in standard V6-style 3D printer nozzles instead of drilling a fixed 1.75 mm hole. In rev 5 the die is the 1/2 in brass hex plug, whose 12 mm hex body leaves room for the thread.

**Status:** Considering. Depends on the plug's solid end-wall thickness, which I still need to measure.

- **For:** Carbon fiber wears dies. A worn nozzle is cheap to replace, and I can measure its bore before and after each CF batch to get wear data.
- **For:** I can test different bore sizes without drilling new caps. Brass V6 nozzles come in 1.4 and 1.8 mm, which bracket 1.75 mm.
- **Against:** Hardened steel nozzles only go up to about 1.2 mm, so the larger sizes are brass and will wear.
- **Against:** The nozzle's narrow channel adds back-pressure. Watch the SERVO42D angle error on the first hot run.
- **Requirement:** At least 4 mm of thread engagement in the plug. If the wall is thinner, use plain drilled plugs instead.
- **Not planned:** No melt filter screen at first. A fine screen would catch fiber clumps and clog.

### Printed drill and tap guide

**Idea:** Print a cup that fits over the cap with a long guide boss: a 2.5 mm pilot hole for drilling and a 6.1 mm hole for holding the M6 tap square.

**Status:** Considering, together with the M6 nozzle idea. Needs caliper measurements of the cap.

- Being square to the face matters more than being exactly centered. The nozzle's hex seals against the cap face, and the melt fills the cap before reaching the nozzle.
- Sequence: 2.5 mm pilot through the guide, open to 5.0 mm, tap M6×1. Blunt the drill edges slightly so they don't grab brass.
- Fallbacks: a shop with a lathe, or just drill more caps to different sizes.

### Buying a pre-made M6 adapter stack

**Idea:** Buy off-the-shelf parts instead of tapping the cap: a 3/4" coupling, a 3/4" × 1/8" NPT bushing, a 1/8" NPT to M6 adapter, and a nozzle.

**Status:** Rejected.

- No one sells a 3/4" pipe cap already tapped M6. ARTME's part uses an M14×1.5 thread and is sold out. Filabot's dies only fit Filabot machines.
- The stack would stick out ~50–60 mm past the heater and cool the melt (est.).
- The M6 adapter I found is 6061 aluminum, rated at room temperature. Holding it near 200 °C slowly weakens it.
- It adds three more threaded joints that could leak.

## Heater

### Rockwool insulation and cover

**Idea:** Wrap the heated zone in rockwool, wrap that in foil, and add a cover.

**Status:** Considering. Recommended either way.

- Insulation doesn't add heat. It only stops heat from escaping.
- Bare barrel outdoors in wind: about 50 W lost from the heated zone (est.). With 25 mm of rockwool: about 5 W (est.).
- It would also keep an unheated die extension close to barrel temperature: about a 3 °C drop insulated vs. 25–30 °C bare (est.).
- Leave the feed zone bare so pellets don't soften early. Leave the die tip and thermocouple clamp exposed.
- A printed cover is fine if it mounts to the base and never touches the barrel. Wear gloves and a mask when cutting rockwool.

### Custom 24 V band heater

**Idea:** The original plan: a 150 W, 24 V mica band heater ordered from AliExpress, since stock band heaters are almost all mains voltage.

**Status:** Dropped. The order never shipped.

### Nichrome wire wrap

**Idea:** Make my own band heater by winding nichrome resistance wire around the barrel.

**Status:** Adopted. Parts not bought yet.

- **Why:** No machining, wraps the full pipe like a band heater, sized exactly for 24 V, and all parts are available in the US.
- **Rev 5 design (est.):** 22 AWG Nichrome 80 at 1.015 Ω/ft, wound on the 1/2 in coupling (27.5 mm OD, 36 mm long). 5.2 Ω gives about 110 W at 24 V and 4.6 A, which takes about 5.1 ft, or 17 turns at a 1.75 mm pitch over about 30 mm. That puts about 4.2 W/cm² into the coupling, inside what mica band heaters run at.
- **Why not 20 AWG on rev 5:** 20 AWG needs about 56 mm of winding at a 2 mm pitch, and the coupling only has 36 mm. 20 AWG still fits on the exposed nipple behind the coupling (about 35 turns), but then the heat sits farther from the die.
- The supply stays at 24 V. At 30 V the coil would make about 170 W, but the drivers and the buck converter share the same bus. 110 W is enough once the barrel is insulated.
- **Current budget (est.):** coil 4.6 A, both drivers about 1-2 A, ESP32 about 0.1 A. That's 6-7 A total on the 10 A supply, which is less than the 6.3 A the band heater alone would have drawn.
- **22 AWG also works:** about 5.1 ft and 18 turns at a 3 mm pitch. The thinner wire runs about twice as hot per unit of surface, so 20 AWG is the first choice.
- **Build:** Two wraps of mica paper (one 30 × 185 mm strip) on the coupling, bare wire wound at 1.75 mm pitch, furnace cement over it, then rockwool. No solder at the ends: fold the ends back and twist, then use screw terminals. The thermocouple moves to the nipple just behind the coupling. See [sheet 1](#drawings).
- **Safety:** Connect the pipe to supply negative so a short trips the bench supply's current limit. Check that the wire-to-pipe resistance reads open before the first heat.
- **Thermal fuse goes on the +24 V side of the coil.** The MOSFET switches the ground side, so one end of the coil is always at +24 V. If the coil touches the barrel, current flows to ground without passing through the MOSFET, so the firmware can't turn it off. With the fuse on the ground side, that current would bypass the fuse too. On the +24 V side, every path through the coil passes the fuse first. See [sheet 3](#drawings).

### Cartridge heaters in a split aluminum block

**Idea:** Copy ARTME 3D's heating element: an aluminum block around the barrel holding two 24 V, 40 W, 6 mm cartridge heaters.

**Status:** Backup if the nichrome wrap doesn't work.

- **For:** Cartridges are cheap, standard 24 V parts with fast shipping.
- **Against:** 80 W total is only enough with insulation. Melting about 0.5 kg/h of PLA takes roughly 45 W (est.).
- **Against:** ARTME's block is sold out and sized for their barrel, so I'd have to make one.
- **No-lathe version:** 1/2" 6061 flat bar, a 1-1/16" hole saw for the bore, a slit to the edge like a shaft collar, and an M5 clamp bolt. Drill the two 6 mm cartridge holes in from the edge.
- **Mounting:** Ream the cartridge holes to 6.0 mm, since a loose fit burns cartridges out. Hold each with an M3 set screw and use high-temperature paste. Use spring washers on the clamp bolts, because aluminum expands about 0.05 mm more than the steel pipe across this bore when hot (est.). See [sheet 2](#drawings).

### MK8 printer heater blocks

**Idea:** Buy standard MK8 heater blocks (20 × 20 × 10 mm, 6 mm cartridge hole, about $12 for 10) and strap one to the top and one to the bottom of the barrel with hose clamps and paste.

**Status:** Backup. Cheaper and easier than machining the split block, but a worse thermal joint.

- The cartridge gets the snug bore it needs, so it won't burn out.
- The weak point moves to the flat block on the round pipe. Contact is a strip about 3 mm wide, so each 40 W block runs about 30 °C hotter than the barrel (est.). It works, but the paste can dry out and the heat goes into two narrow strips.

### Cartridges C-clamped to the barrel

**Idea:** Skip the block and C-clamp the cartridges straight onto the pipe.

**Status:** Rejected.

- A round cartridge on a round pipe only touches along a line. Each 40 W cartridge puts out about 10.6 W/cm², and it's only rated for that inside a snug bore. With line contact it overheats and burns out.
- A C-clamp is fine for holding block halves together during a short bench test.

### Aluminum foil block

**Idea:** Build the heater block out of layered aluminum foil.

**Status:** Rejected.

- Heat moves well along a sheet of foil but badly from one layer to the next. Every layer boundary is a thin air gap, and air conducts about 7,000× worse than aluminum.
- 6 mm of layered foil insulates about as well as 2 mm of rockwool (est., assuming ~5 µm gaps). The cartridge would burn out.

### Copper wire heater

**Idea:** Use copper wire instead of nichrome for the wrap.

**Status:** Rejected.

- Copper's resistance is about 65× too low. Getting 5.2 Ω would take about 155 m of 20 AWG. A short wrap would need about 36 A at 3 V, which my supply can't provide.
- Thin enough copper means magnet wire, whose enamel is rated to about 240 °C at best. Copper also oxidizes at those temperatures, and its resistance nearly doubles by 250 °C.
- Copper heaters do work in PCB heated beds, but those only reach about 110 °C.

### Mica-insulated heater wire

**Idea:** Buy heater wire that comes with mica and fiberglass insulation instead of bare nichrome.

**Status:** Rejected for the coil. Used for the hot leads.

- Most "mica heater wire" (type MG) has a nickel-plated copper conductor. It's made to carry current to a heater, not to be one, so it has the same problem as copper.
- Built-in insulation would also add a layer between the wire and the pipe. Separate mica paper plus furnace cement transfers heat better.
- 20 AWG MG wire is right for the first ~15 cm of lead from the coil terminals, where ordinary insulation would soften.

### Other heaters

- **Silicone strip or pad heater:** Rejected. Most are rated to about 200–230 °C, which leaves no margin over the melt temperature.
- **Stock 120/230 V band heater:** Rejected. Keeping mains voltage out of the machine is a fixed decision. Running a 150 W, 120 V band at 30 V only gives about 9 W.
- **Reordering a 24 V band heater:** Not pursuing. It's another multi-week wait with the same risk.

## Feed

### Hopper size

**Status: Considering.** Sized from what the machine can actually use, not from the throat.

Output limits (est.):

- 1.75 mm PLA filament is about 3.0 g/m, so a 1 kg spool is about 335 m.
- Heating PLA from 20 to 180 °C plus melting takes about 320 J/g. The coil is about 110 W, so the hard ceiling is about 1.2 kg/h. With realistic losses (about 45 W into the melt), about 0.5 kg/h.
- Hand pulling at 1 m/min is about 180 g/h, so the first runs are pull-limited, not heater-limited.

Size: one ~300 g batch between refills, keeping the build guide's rule that the hopper stays at least a third full. With PLA pellet bulk density about 0.75 g/cm³ (est.), that is 400 cm³ usable and about 600 cm³ total (450 g full). That covers 35 min at the heater limit or about 1.5 h of hand pulling. Bigger buys nothing: the pellet pressure at the throat stops rising after a column 2–3 widths tall.

Geometry (proposed):

- Pyramid frustum from the 18 × 32 mm throat to a 90 × 100 mm top, 62 mm tall, then 40 mm of straight walls. Total about 100 mm tall, about 600 cm³.
- Long walls 30° from vertical, end walls about 29°. The inside corners run about 38° from vertical, the shallowest path in the hopper, so fillet them at 10 mm or more to avoid dead zones.
- Prints upside down on its rim as now; 60° from the bed needs no supports.
- Walls 1.6 mm (4 perimeters at 0.4 mm, no infill). Pellet pressure is only about 1 kPa (Janssen, est.), giving about 1 MPa bending stress and 0.3 mm deflection on a 100 mm panel, so thickness is set by handling and sealing, not load. Thicken the mounting flange to 4 mm with screw bosses, and add a 3 mm top rim lip for stiffness.

Flow risk: the throat's short side (18 mm) is only about 4–6 pellet diameters, which is near the bridging limit for slot outlets. The turning auger under it helps. Watch for this in check C4.

Composite runs: a full hopper of loose fiber and pellets will segregate (fines and fiber sift down or hang up on the walls), so the fiber fraction drifts along the filament. For fiber passes, premix in weighed 30–50 g charges and top up often so the level stays roughly constant, rather than filling once.

## Decided: rev 5 barrel end

Two designs were on record. Rev 5 was chosen on Dec 8: its auger case is already printed, it keeps the barrel uncut, and it matches the Lyman screw size. [BUILD_GUIDE.md](BUILD_GUIDE.md) now describes rev 5, and [sheet 5](#drawings) shows the stack.

| Part | Rev 5 "barebones" | Build guide v1 (this repo) |
|---|---|---|
| Auger | Irwin 5/8 × 17 in ship auger | Irwin 47412, 3/4 × 17 in |
| Barrel | 1/2 in nipple + malleable coupling | 3/4 × 12 in black nipple |
| Feed | Pellets drop through an 18 × 32 mm throat in the printed auger case; the barrel is not cut | 35 × 16 mm slot cut through the top of the barrel; hopper clamped over it |
| Thrust | 51102 ball bearing, split collar, second flange | AXK1528 needle bearing, steel thrust bar |
| Housing | Printed auger case, MDF plate, 4 tie rods | Printed bulkhead |
| Die | 1/2 in NPT brass hex plug | 3/4 in brass cap |
| Sensor | MAX6675 | MAX31855 |
| Cooling | None (runs outdoors) | 24 V 80 mm fan |

Moving to rev 5 changed the heater wire from 20 to 22 AWG (see the nichrome section) and the die from the cap to the hex plug.

## Follow-ups

- [x] Choose the barrel end: rev 5 (Dec 8).
- [x] Rewrite the build guide for rev 5, the nichrome heater and CAN.
- [ ] Measure the coupling OD (27.5 mm assumed) and the hex plug's solid end wall.
- [ ] Measure the flange bolt circle (57 mm assumed) and the collar width.
- [ ] Measure the printed hopper's volume and throat alignment; decide whether to reprint at about 600 cm³.
- [x] Rebuild the renders for rev 5 (`docs/img/rev5_*.jpg`, script in `scripts/render/`). Auger case, hopper and MDF leg are approximated until their CAD is exported.
- [ ] Rebuild the interactive model for rev 5 (still v1).

## Drawings

Concept drawings, not built yet. The SVG next to each PNG can be edited.

### Sheet 1: Nichrome heater, rev 5

![Half section through the 1/2 inch coupling: the nipple threaded in from the left, the brass hex plug die on the right with its 1.75 mm hole, two wraps of mica paper, 17 turns of 22 AWG nichrome over 30 mm of the coupling, furnace cement, 25 mm of rockwool, the thermal fuse on the cement, and the thermocouple clamped on the nipple. The lower half shows the outside with both coil tails running down to screw terminals.](docs/img/heater-nichrome-wrap.png)

The coil sits on the coupling between its raised end bands, so the heat is next to the die, where the band heater would have been. The thermocouple moved to the nipple because the coil now covers the coupling.

### Sheet 2: Cartridge clamp block (backup)

![Section and side view of a 76 by 64 mm aluminum block cut from half-inch flat bar. A 27 mm bore holds the barrel. A slit runs from the bore to the bottom edge and is closed by an M5 cap screw in a counterbore with a spring washer. Two 6 mm reamed holes, 20 mm deep and 44 mm apart, hold the cartridge heaters, each locked by an M3 set screw from the side.](docs/img/heater-cartridge-clamp.png)

The no-lathe version of the ARTME-style cartridge block: hole saw for the bore, hacksaw for the slit, drill press for everything else. Only needed if the nichrome coil fails.

### Sheet 3: Heater wiring

![Schematic: bench supply through its output button to the 24 V bus. From the bus, the thermal fuse TF1 feeds the nichrome coil R1, then the MOSFET module Q1 switches the coil to ground. The ESP32 drives Q1 from GPIO23. A dashed outline marks TF1 and R1 as mounted on the barrel, and the barrel is bonded to ground.](docs/img/heater-wiring.png)

Corrects the fuse position from the first wiring plan: the thermal fuse is now on the +24 V side of the coil, so a coil-to-barrel short still passes through it.

### Sheet 4: Motor test wiring

![Schematic for the gearbox bench test. The bench supply feeds +24 V and ground rails through lever connectors to both SERVO42D drivers. The ESP32 on USB connects GND, 3V3, GPIO21 and GPIO22 to an SN65HVD230 CAN transceiver, whose CANH and CANL lines run to driver 1 and on to driver 2, with a 120 ohm terminator at the driver 2 end. One shared ground wire joins the ESP32 side to the ground rail.](docs/img/can-test-wiring.png)

Wiring for the first CAN test of the PLA gearbox. Driver 1's terminals each take two wires so the bus continues to driver 2. Chaining power through driver 1 is fine at this light load. The finished machine should have separate power runs to each driver.

### Sheet 5: Rev 5 stack

![Proportional half section along the auger axis on the plywood base: gearbox plates, auger with hex, round shank and flight, thrust flange with the 51102 bearing and collar, printed auger case with the feed throat open on top under the hopper, MDF block, front flange, tie rod shown dashed, nipple, coupling with the coil, and the hex plug die. Feet and the MDF leg run down to the base, 110 mm below the axis.](docs/img/rev5-stack.png)

The whole rev 5 barrel end in one view, with the z position of every part in the item list. It shows the thrust path: back-pressure goes from the collar into the 51102 and flange #2, then into the tie rods, and never into the gears.
