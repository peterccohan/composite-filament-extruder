# Pellet Extruder Build Manual (rev 5)

Home Workshop Engineering · rev 5 · updated Dec 2026

Everything needed to build the desktop filament extruder: a 5/8 in ship-auger screw in a 1/2 in black-steel barrel, driven by two NEMA 17s through a printed 20:1 gearbox, heated by a self-wound 24 V nichrome coil on the barrel coupling, and controlled by an ESP32 over CAN. It runs outdoors behind a wind barrier, so still cold air cools the filament and there is no fan.

![Section drawing of the rev 5 stack along the auger axis: gearbox output, thrust flange with 51102 bearing and collar, printed auger case with feed throat, MDF block, front flange, barrel nipple, coupling with nichrome coil, and brass hex plug die.](docs/img/rev5-stack.png)

| Spec | Value |
|---|---|
| Screw | 5/8 in ship auger (Irwin 3043007B), cut to about 260 mm, 176 mm flighted |
| Drive | 2× NEMA 17 + MKS SERVO42D → 20:1 → about 12 N·m predicted, 15 RPM max |
| Heat | Nichrome 80 coil on the 1/2 in coupling, 5.2 Ω, 110 W at 24 V, ESP32 PID |
| Die | 1/2 in NPT brass hex plug, 1.75 mm hole |
| Axis height | 110 mm above the base |
| Footprint | 610 × 305 mm (24 × 12 in) plywood |

> [!NOTE]
> This guide replaces v1 (3/4 in barrel, bulkhead, steel thrust bar, brass cap, band heater, fan). The gearbox is the same in both. The rev 5 renders are `docs/img/rev5_*.jpg`; the older renders in `docs/img/m_*.jpg` and the interactive model in [`docs/`](docs/) still show v1 and are kept for history. Printed-part files are not in this repository yet.

![Section render of rev 5 cut along the auger axis, seen from the front: the gearbox and motors at the left, the auger hex in the output gear, the thrust stack inside the auger case, pellets' path from the hopper down through the 18 x 32 mm throat onto the auger flight, the MDF block and floor flange, the flight running through the nipple and coupling, and the brass hex plug die at the right.](docs/img/rev5_cut.jpg)

*Concept render, cut along the axis. Positions follow the z table in [Part F](#part-f-frame-and-barrel-stack). The auger case, hopper and MDF leg shapes are approximations.*

## Contents

- [What changed from v1](#what-changed-from-v1)
- [Before you start](#before-you-start)
- [Parts](#parts)
- [Part P: Prep work](#part-p-prep-work)
- [Part G: Gearbox](#part-g-gearbox)
- [Part F: Frame and barrel stack](#part-f-frame-and-barrel-stack)
- [Part H: Hopper and heater](#part-h-hopper-and-heater)
- [Part W: Wiring](#part-w-wiring)
- [Part S: Firmware rules](#part-s-firmware-rules)
- [Part C: First run](#part-c-first-run)
- [Running it](#running-it)
- [Troubleshooting](#troubleshooting)
- [Key dimensions](#key-dimensions)

## What changed from v1

| Area | v1 | Rev 5 |
|---|---|---|
| Barrel | 3/4 × 12 in nipple, feed slot cut in the pipe | 1/2 × 4 in nipple; the barrel is not cut |
| Feed | Slot in the barrel, hopper clamped over it | 18 × 32 mm throat in the printed auger case |
| Screw | 3/4 in Irwin 47412 | 5/8 in Irwin 3043007B, cut to about 260 mm |
| Thrust | Steel flat bar + AXK1528 needle bearing | Second 1/2 in floor flange + 51102 ball bearing + steel collar |
| Front support | Printed bulkhead | Printed auger case + MDF block + floor flange #1, tied by four 1/4-20 rods |
| Die | 3/4 in brass cap | 1/2 in coupling + brass hex plug |
| Heater | 24 V 150 W band heater | Self-wound nichrome coil (the custom band heater never shipped) |
| Sensor | MAX31855 + ring thermocouple | MAX6675 + its M6 probe |
| Motor control | STEP/DIR to both drivers | CAN bus, one ID per driver |
| Removed | | Fan, fan stand, gasket rope, inline fuse, separate e-stop (the supply's output button cuts all power) |

## Before you start

### Safety

- The coupling and plug run at 180–200 °C and stay hot for more than 30 minutes after power-off. Touch them only with heat gloves.
- Never run the heater without all three protections: the firmware cutoffs, the 240 °C thermal fuse, and the supply's current limit.
- Everything on the machine is 24 V DC. Only the bench supply plugs into the wall.
- The output makes about 12 N·m. Keep fingers out of the hopper throat while the screw turns, and turn the supply output off before clearing a jam.
- In CAN speed mode a driver keeps turning at the last speed it was sent. If the ESP32 crashes, the screw keeps going, so the supply's output button is the stop.
- Wear eye protection when cutting steel, a mask when drilling PAHT-CF or cutting MDF, and gloves and a mask when cutting rockwool.
- Run it outdoors or in a ventilated space, and never leave it unattended while it is hot.

### Tools

- Drill press (or a drill with a printed guide), 1.75 mm and 6.5–7 mm bits, center punch
- Hacksaw or angle grinder for the auger and the threaded rod
- Two pipe wrenches (or a vise and one wrench), a file, a deburring tool
- Calipers, multimeter, crimper, hex keys, 7/16 in wrench
- Soldering iron for the heat-set inserts, and a luggage scale for the torque test

## Parts

### Printed parts

| # | Part | Qty | Material | Print notes |
|---|---|---|---|---|
| 00 | Fit-test coupon | 1 | PAHT-CF | Print first: bearing pockets, hex, D-shaft and insert holes |
| 01 | Motor pinion 15T | 2 | PAHT-CF | Hub up. Rev 5 pinions are a press fit on the D-shaft |
| 02 | Compound gear 75T + 15T | 1 | PAHT-CF | 75T face down |
| 03a / 03b | Output gear 60T, rear and front halves | 1 + 1 | PAHT-CF | Apex face down, no supports |
| 04 / 05 | Back plate, front plate | 1 + 1 | PETG or PAHT-CF | Inner face down |
| 06 | Standoff 41 mm | 4 | PETG | The lower two become the feet in F4 |
| 07 | Axle spacer 1 mm | 2 | PAHT-CF | |
| 08a / 08b | Gearbox feet A and B | 1 + 1 | PETG | Tab on the bed |
| 09 | Auger case | 1 | PAHT-CF | Foot down, 5 walls, 40% gyroid, about 250–300 g. Glue stick, bed 80–100 °C, door closed while it cools |
| 10 | Hopper | 1 | PETG or PLA | Upside down on its rim, no supports |

The PLA gearbox prototype uses the same files printed in PLA.

### Purchased parts

**Barrel and thrust**

- Irwin 3043007B 5/8 × 17 in ship auger
- 1/2 × 4 in black nipple, 1/2 in black malleable coupling, Dixon HHP4M 1/2 in NPT brass hex plug
- 2× 1/2 in black floor flange (#1 front, #2 thrust)
- 51102 thrust ball bearing; steel set-screw shaft collar sized to the auger's round shank (two-piece if a solid collar won't pass the hex)
- 1/4-20 × 36 in threaded rod, 8 nuts, 8 washers
- 1/2 in MDF (a 12 × 24 in sheet is plenty), 2 × 2 ft plywood panel, #8 × 3/4 in wood screws

**Heater**

- Nichrome 80 resistance wire, **22 AWG** (0.025 in), 25 ft spool
- Flexible mica paper sheets
- Furnace cement (rated about 2000 °F)
- 2 brass or stainless screw terminals; about 2 ft of 20 AWG mica-glass (MG) high-temperature lead wire
- NEC SF240E 240 °C thermal fuse, bare butt splices (16–14 AWG)
- Rockwool, aluminum foil, foil tape
- Small hose clamp for the thermocouple

**Electronics**

- MAX6675 module + K-type M6 probe
- Dual D4184 MOSFET trigger module
- SN65HVD230 CAN transceiver module
- 16 AWG stranded wire (red + black), lever connectors, ring terminals, jumpers

**Already owned:** 2× NEMA 17 + MKS SERVO42D, 608 and 6705-2RS bearings, M3 heat-set inserts, M8 × 70 and M5 × 60 hardware, 30 V 10 A bench supply, ESP32-WROOM-32, 10 kΩ potentiometer, P1S with PAHT-CF.

> [!WARNING]
> **Measure these before printing or drilling.** They are set from typical catalog values.

| Measure | Design value | Affects |
|---|---|---|
| 1/2 in coupling outside diameter | 27.5 mm | Mica strip and coil length |
| Floor flange bolt circle and hole size | 57 mm circle, 7.1 mm holes | Tie-rod holes in the auger case and MDF block |
| Collar width | 10–11.5 mm | Bearing pocket in the auger case is 21 mm deep; the 51102 takes 9 mm |
| Auger hex shank across the flats | 11.11 mm (7/16 in) | Output gear hex bore |
| Nipple bore vs. auger flight | 15.8 mm vs. 15.9 mm | Bore the nipple to 5/8 in only if the auger rubs |

## Part P: Prep work

### P1: Auger

1. Measure the round shank and hex on the uncut bit.
2. Cut from the tip end, leaving it 10 mm longer than the 260 mm target, then grind the tip to a blunt taper and square the cut.
3. Spin it inside the nipple by hand. If it rubs, file the high spots on the flight, or bore the nipple to 5/8 in.

### P2: Die plug

1. Center-punch the plug's hex face and drill 1.75 mm straight through, on a drill press if you have one.
2. Chamfer the inlet side about 90° and deburr. Keep at least 3 mm of solid end wall.

### P3: MDF block and tie rods

1. Cut a 70 × 70 mm square from the 1/2 in MDF. Drill a 19 mm center hole and four 6.5–7 mm rod holes on the flange's bolt circle. Mark the holes from your actual flange if it isn't 57 mm.
2. Cut four 107 mm (about 4-1/4 in) lengths of 1/4-20 rod and clean the thread ends.

### P4: Heat-set inserts

Six inserts in the output gear's rear half, pressed in straight and flush. Rev 5 pinions take no inserts.

## Part G: Gearbox

Build it flat on the bench, back plate down, with four standoffs. It mounts to the frame in F4.

![Exploded gearbox along its axis: motors, back plate, pinions, compound gear, output gear halves, standoffs and front plate.](docs/img/g_exploded.jpg)

*Stage 1: two 15T pinions drive the shared 75T (5:1). Stage 2: the 15T herringbone drives the 60T output (4:1).*

### G1: Bearings and motors

![Back plate with both motors mounted underneath.](docs/img/g1.jpg)

1. Press a 6705 into each plate from the inner face until it seats. Press a 608 into each end of the compound gear. Push on the outer race only.
2. Mount the motors on the outer face of the back plate, connectors pointing the same way.
3. The inner two motor screws sit under the 75T gear, which runs 1 mm above the plate. Leave them out, or use screws short enough to stay inside the counterbores.

### G2: Pinions, then check direction

![Two 15T pinions on the motor shafts above the back plate.](docs/img/g2.jpg)

1. Press each pinion onto its D-shaft, hub away from the plate, teeth 1 mm above the plate. A 1 mm axle spacer makes a good shim.
2. Mark shaft and hub with a paint pen so slip is visible later.
3. Run each motor alone over CAN (see Part W) and confirm both pinions turn the same way. If one doesn't, invert that motor in the firmware.

> [!WARNING]
> **Do this check now.** Two motors fighting each other strip teeth within seconds.

### G3: Join the output gear

![Output gear halves separated with six screws above.](docs/img/g3.jpg)

1. Put the apex faces together. Any of the six bolt alignments works.
2. Drive 6× M3 × 10 into the inserts in a star pattern.
3. Push the auger hex through both halves. It should slide in without catching at the seam.

### G4: Drop in the gear pair together

![Compound gear and output gear held meshed together above the back plate.](docs/img/g4.jpg)

1. Push the M8 bolt and a washer up through the back plate, then add a 1 mm spacer.
2. Mesh the compound gear's 15T herringbone with the 60T by hand, apexes level.
3. Lower both at once: the output's rear journal into the back 6705, the compound gear onto the M8 with the 75T engaging both pinions. Add the second spacer.

> [!WARNING]
> **Don't slide one in after the other.** Herringbone teeth can't enter mesh along the axis; they jam.

### G5: Standoffs and front plate

![Front plate lowering onto four standoffs.](docs/img/g5.jpg)

Stand four 41 mm standoffs on their holes and lower the front plate so its 6705 slides over the output's front journal and the M8 comes through.

### G6: Bolt up and test

![Closed gearbox with M5 bolts through the standoffs.](docs/img/g6.jpg)

1. Fit 4× M5 × 60 with washers and nuts, tightened in a cross pattern. Tighten the M8 nylock only until snug.
2. Turn the output with a 7/16 in socket. It should feel firm and even, with no tight spots.
3. Grease the teeth lightly with PTFE grease. Run slowly first, then at 300 motor RPM.
4. Torque test: clamp the gearbox, put a 0.5 m lever on the output with a luggage scale at its end, and load it slowly. 2 kg on the scale is about 10 N·m. Stop at the first skip. The prediction is about 12 N·m; record what you measure.

## Part F: Frame and barrel stack

Directions are seen from the front (the long edge you work from): motors on the left, die on the right. The stack from the motor end is: flange #2 → 51102 → collar on the auger, auger case, MDF block, flange #1, nipple, coupling, plug. Four tie rods clamp flange #2 to flange #1 through the case and the MDF. See the drawing at the top for positions.

### F1: Base and auger case

1. Rip the 2 × 2 ft panel to 610 × 305 mm (24 × 12 in). The gearbox plates are 241 mm wide, so a narrower board won't fit.
2. Draw the machine centerline along the board, 150 mm from the front edge.
3. Place the auger case on the centerline with its motor-side face 167 mm from the left end, and screw the foot down with four #8 screws. If one foot corner lifted while printing, shim that screw with a washer.

### F2: MDF block, flange #1, barrel, coupling

1. Tighten the nipple into flange #1's hub with two pipe wrenches.
2. Thread the coupling onto the nipple's other end, hand tight plus a quarter turn. Leave the plug out until F3.
3. Set the MDF block against the case, then flange #1 against the MDF, flat face toward the motor.

### F3: Thrust stack and auger

1. Slide onto the shank from the hex end: the collar, then the 51102 (small-bore washer toward the collar), then flange #2 (flat face toward the bearing). Grease the balls.
2. Feed the auger in from the motor side through the case, the MDF, flange #1 and the barrel.
3. Push the four rods through flange #2, the case, the MDF and flange #1. Washers and nuts on both ends; tighten evenly.
4. Pull the auger back so the bearing seats against flange #2, then slide the collar against the bearing and lock its set screw on the round shank.
5. Look into the coupling: the tip should stop 4 mm short of where the plug's inner face will sit. Trim if needed, then thread in the plug.

> [!WARNING]
> **Stack order matters.** Back-pressure pushes the auger toward the motors, so the collar must sit on the nozzle side of the bearing and press it into flange #2. Reversed, the collar just slides off the load.

### F4: Mount the gearbox

1. Swap the two lower standoffs for feet A and B, one at a time.
2. Set the gearbox on the base and slide its output over the auger hex.
3. Push it toward the case until the hex bottoms in the output gear, then back off 3 mm. The hex must never bottom, or the gears take the thrust.
4. Check at least 25 mm of hex engagement (40 mm by design), align by eye on the centerline, and screw the feet down through their slots.

## Part H: Hopper and heater

### H1: Hopper

Set the hopper on the case so its throat lines up with the case's 18 × 32 mm feed opening. Fix it with two short screws or a bead of high-temperature silicone. The case end stays cool, so PETG or PLA is fine.

![Close render of the hopper sitting on top of the auger case: its flat base flange rests on a raised pad around the feed throat and is held by two screws, one at each end of the throat. The MDF block, floor flange with tie-rod nuts, black nipple, thermocouple clamp, cement-covered heater and brass die are in the foreground.](docs/img/rev5_close.jpg)

### H2: Nichrome coil

![Section through the coupling showing two wraps of mica paper, 17 turns of 22 AWG nichrome, furnace cement, rockwool, the thermal fuse and the thermocouple behind the coupling.](docs/img/heater-nichrome-wrap.png)

1. **Cut and check the wire.** Cut about 5.1 ft of 22 AWG Nichrome 80 and trim until it reads 5.2 Ω on the meter. That gives 110 W and 4.6 A at 24 V.
2. **Insulate the coupling.** Cut a 30 × 185 mm strip of mica paper and wrap it twice around the coupling body, between the raised end bands. Tape only the outer end.
3. **Wind the coil.** Start 3 mm in from the plug-side band and wind 17 turns at a 1.75 mm pitch, about 30 mm in all. Adjacent turns must not touch. A printed comb or a cotton string wound alongside keeps the spacing.
4. **Ends.** Fold the last 5 cm of each end back on itself and twist. Bring both tails out the bottom to screw terminals on a bracket below the barrel. No solder anywhere in the hot zone.
5. **Cement.** Cover the winding with furnace cement and cure it as the tub says.
6. **Check.** Wire to coupling must read open (megaohms or more) after winding and again after the cement cures.

### H3: Thermocouple and thermal fuse

1. **Thermocouple:** clamp the MAX6675's M6 probe to the nipple just behind the coupling with the small hose clamp. It reads a few degrees below the die; tune the setpoint to the filament.
2. **Thermal fuse:** clamp it to the outside of the cement in the **+24 V lead** of the coil, joined with bare butt splices. On the +24 V side, a short from the coil to the barrel still passes through it.
3. **Barrel ground:** crimp a ring terminal to a GND wire and put it under a flange #1 nut.

### H4: Insulation

Wrap rockwool (about 25 mm thick) over the coupling and the nipple back to flange #1's hub, then foil, then foil tape. Leave the plug face and the thermocouple clamp screw exposed. Nothing printed may touch the hot metal.

## Part W: Wiring

![Heater power circuit: supply, output switch, thermal fuse, nichrome coil, MOSFET low-side switch, ESP32 GPIO23, barrel bonded to ground.](docs/img/heater-wiring.png)

![CAN bench-test wiring: ESP32 on USB, SN65HVD230 transceiver, CANH and CANL chained to both SERVO42Ds, shared ground.](docs/img/can-test-wiring.png)

| ESP32 pin | Connects to |
|---|---|
| GPIO21 / GPIO22 | CAN transceiver TX / RX |
| GPIO23 | MOSFET module TRIG (PWM) |
| GPIO5 / 18 / 19 | MAX6675 CS / SCK / SO; VCC to 3V3 |
| GPIO34 | Speed potentiometer wiper (pot across 3V3 and GND) |
| GND | Supply GND (common ground) |

- **Drivers:** Mode SR_vFOC, CanRate 500K, CanID 1 and 2, the same current (Ma) on both, CanRSP enabled. 120 Ω at each end of the bus.
- **Power:** one 24 V supply, current limit 9.5 A. The coil draws 4.6 A and both drivers about 1–2 A. Run separate +24 V and GND wires from the lever connectors to each driver.
- **ESP32 power:** buck converter set to 5.0 V into the 5V/VIN pin. Never plug in USB while the buck is connected; for logging, disconnect the buck's +5 V and keep its ground.

## Part S: Firmware rules

| Behavior | Rule |
|---|---|
| Heater control | PID on the MAX6675 reading, slow PWM (about 1 Hz). PLA setpoint 175–185 °C. |
| Over-temperature (latching) | Heater off above 230 °C |
| Heating watchdog (latching) | Heater off if it has been on for 60 s and the temperature rose less than 5 °C |
| Sensor fault (latching) | Heater off on any MAX6675 fault or an out-of-range reading |
| Cold-screw interlock | The screw won't turn until the barrel is within 5 °C of setpoint and has stayed there for 10 minutes |
| Motor link | Both drivers answer on CAN at startup, or the screw stays locked. Speed capped at 300 motor RPM. |
| Speed | The potentiometer sets 0–15 screw RPM, ramped, never stepped |
| Logging | Once a second over USB: temperature, setpoint, PWM %, screw RPM, both drivers' measured speed |

## Part C: First run

| # | Check | Pass when |
|---|---|---|
| C1 | Cold spin, empty: screw at 5 RPM. Viewed from the motor end, a right-hand auger turns clockwise. | No rubbing or clicking, and the flight moves toward the die |
| C2 | Electrical: supply at 24.0 V, limit 9.5 A. Measure the coil through the thermal fuse, wire to barrel, and barrel to GND. | About 5.2 Ω; wire to barrel open; barrel grounded |
| C3 | Heater, empty barrel, outdoors (the mica binder may smoke once): 100 °C, then 180 °C. Tune the PID, then trip each cutoff on purpose. | Overshoot under about 5 °C; every cutoff shuts the heater off |
| C4 | Heat soak at 180 °C for 10 minutes. Load dried PLA (4 h at 50–55 °C) to a third of the hopper. Screw at 5 RPM. | Purge comes out, then runs clean |
| C5 | Pull by hand at an even pace. Measure with calipers every 30 cm; record RPM, temperature and pull speed. | Diameter roughly steady. ±0.05 mm needs the v2 puller. |

## Running it

- Heat to setpoint and wait 10 minutes. Start the screw slowly and ramp up. Keep the hopper at least a third full.
- To stop: stop feeding, run until the output thins, stop the screw, then turn the heater off.
- Always heat-soak fully before turning the screw. Cold PLA in the barrel will stall the gearbox.
- When switching blends, purge with plain PLA until clean and log the purge mass.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Screw turns, nothing comes out | Pellets bridging in the throat, or the case end got warm | Check the throat; keep insulation off the case and MDF |
| Motors stall or skip | Barrel not soaked, RPM too high, or die blocked | Finish the soak, lower RPM, clear the die |
| One motor reports opposite speed | Motors fighting | Stop at once; invert that motor in firmware |
| Output surges thick and thin | Temperature swinging, hopper low, uneven pulling | Retune the PID, keep the hopper fed |
| Bubbles, popping | Wet pellets | Dry them 4 h at 50–55 °C |
| Brown or smoky output | Too hot, or sitting hot too long | Drop 5–10 °C; don't idle at temperature |
| Coil reads well under 5.2 Ω | Turns touching each other | Respace before cementing; recheck |
| Coil-to-barrel not open | Wire through the mica | Rewrap; check for burrs on the coupling |
| Collar creeps | Set screw on the hex flat or loose | Re-seat on the round shank and retighten |
| Thermal fuse blew | Firmware didn't stop the heater | Find out why before replacing it |

## Key dimensions

Positions along the auger axis (z), from the inner face of the gearbox back plate. The axis is 110 mm above the base.

| Item | z (mm) |
|---|---|
| Auger hex in output gear | 8 – 60 |
| Gearbox front plate | 41 – 49 |
| Floor flange #2 (hub, plate) | 52 – 72 |
| 51102 bearing | 72 – 81 |
| Collar | 81 – 91 |
| Auger case (bearing pocket 72 – 93) | 72 – 142 |
| Feed throat | 104 – 136 |
| Flight | 92 – 268 |
| MDF block | 142 – 154.7 |
| Floor flange #1 (plate, hub) | 154.7 – 174.7 |
| Nipple | 160.7 – 262.3 |
| Thermocouple (on nipple) | ≈ 241 – 246 |
| Coupling | 249 – 285 |
| Nichrome coil | ≈ 252 – 282 |
| Auger tip | 268 |
| Plug thread / hex | 272 – 285 / 285 – 297 |
| Filament exit | 297 |

Tie rods run z 60 – 167 (107 mm cut length) on the 57 mm bolt circle at 45°, 135°, 225° and 315°.

---

*Build manual and renders built by hand in Onshape (CAD) then organized by Claude (anthropic)*
