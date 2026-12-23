# Hand-Cranked Puller Build Guide (v1)

**Status:** designed, not printed or tested. The speed, torque and heat figures here are calculated. Fits are untested.

This is separate from the [extruder build guide](../../BUILD_GUIDE.md). For how the mechanism works, see the [README](README.md).

![Exploded view of the puller, from the crank on the left to the governor lid on the right.](renders/exploded.png)

| Spec | Value |
|---|---|
| Pull speed | 1.26 m/min nominal, trims over about 1.1 to 1.4 m/min |
| Crank | Counterclockwise from the front, about 75 to 85 RPM, never below 60 |
| Gearing | 18:1 up to the governor, 6:1 down to the wheel |
| Governor | About 1,080 RPM |
| Clutch | Slips at about 0.2 N·m, or 4 N at the handle |
| Filament height | 110 mm above the board, same as the extruder |
| Printed parts | About 546 g PLA plus supports, 3 g TPU |

## Safety

- Keep the drum lid on whenever the crank turns. It is meant to contain the flyweights.
- Keep fingers, hair and sleeves away from the gears.
- Wear eye protection when fitting springs and sawing the rod.
- Stop if the drum feels hot. PLA softens near 55 °C.
- Have someone with machine experience look it over before the first run.

## Parts to buy

| Part | Qty | Where it goes |
|---|---|---|
| 608 bearing | 9 | 8 on shafts, 1 as the roller |
| M8 x 70 hex bolt | 2 | Wheel, governor |
| M8 threaded rod, 12 in | 1 | Cut to 124 mm and 49 mm |
| M8 plain nut, 6.5 mm tall | 7 | 4 on shafts, 3 as flyweight mass |
| M8 nylon lock nut, 8 mm tall | 1 | Clutch |
| M5 x 60 socket screw | 5 | 4 frame, 1 handle |
| M5 plain nut | 4 | Frame |
| M5 nylon lock nut | 1 | Handle |
| M3 x 16 socket screw | 6 | 3 flyweight pivots, 3 speed screws |
| M3 x 12 socket screw | 1 | Roller |
| M3 x 10 socket screw | 4 | 3 lid, 1 idler pivot |
| M3 heat-set insert for a 4 mm hole | 10 | 1 front plate, 3 drum, 6 rotor |
| #8 x 3/4 in wood screw | 6 | Feet |
| Compression spring, 0.8 mm wire, 8 mm OD, 25 mm long | 4 | 3 clutch, 1 roller arm |
| Compression spring, 0.5 mm wire, 5 mm OD, 10 mm long | 3 | Governor speed |
| Wool felt, 2 mm | 100 x 50 mm | Two clutch rings |
| Wool felt, 1.5 mm | 70 x 10 mm | Three brake pads |
| Aluminum foil tape | 210 x 20 mm | Drum lining |

Also: medium thread locker, contact cement, light oil and PTFE grease.

**Tools:** soldering iron (for the inserts), hacksaw and vise, file, calipers, kitchen scale that reads 0.1 g, 2.5 and 4 mm hex keys, 8 and 13 mm wrenches, drill, scissors, sharp knife.

## Part 1: Print

> [!WARNING]
> **Test one bearing pocket first.** The pockets are 22.15 mm for a 22 mm bearing. Print a small ring with that hole. The bearing should press in by hand and stay put. Fix the size before printing the two big plates.

| File in [`print/`](print/) | Parts | Filament |
|---|---|---|
| `puller-plate-1-pla.3mf` | Front plate, crank gear, idle gear, rotor, one cap | About 218 g PLA |
| `puller-plate-2-pla.3mf` | Rear plate with drum, pressure plate, spring plate, crank arm, idler arm, governor gear, 4 standoffs, 2 spacers, one cap | About 228 g PLA |
| `puller-plate-3-pla.3mf` | 96-tooth gear, wheel, clutch disc, lid, handle, 3 flyweights | About 111 g PLA plus supports |
| `puller-plate-4-tpu.3mf` | Tire | About 3 g TPU, from the external spool |

The files carry walls and infill for each part. Only the clutch disc needs supports, so check the slicer kept them. Loose parts are in [`stl/`](stl/). PETG is a better choice for the rear plate if it will run long or on hot days.

## Part 2: Prep

1. **Rod.** Run a spare nut past each mark, saw at 124 mm and 49 mm, bevel the ends with a file, then back the nut off to clean the thread.
2. **Clutch rings.** Cut two from the 2 mm felt: 46 mm outside, 22 mm hole.
3. **Brake pads.** Cut three from the 1.5 mm felt, 22 x 10 mm, all alike.
4. **Inserts.** Set the iron near 220 °C and press lightly until flush: one in the front plate's round post, three in the drum lugs, three in the rotor disc, three in the side of the rotor hub. None may stick out of the rotor's flat side.
5. **Drum.** Sand any bumps off the inside, then line it with one smooth turn of foil tape. It is meant to spread the brake's heat.
6. **Governor bearings.** Pull the seals on two 608s, wash out the grease and add a drop of light oil. Thick grease slows the governor.

## Part 3: Gears

![See-through view showing where each gear sits between the plates.](renders/geartrain.png)

1. **Bearings.** Press four into each plate from the inside, pushing on the outer ring only. The two oiled ones go in the governor position, behind the drum. Rest the front plate on two stacks of books, since it has posts underneath.
2. **Wheel.** Stretch the tire over the wheel. Push an M8 x 70 bolt in from the front with its head in the hex pocket.
3. **Wheel gear.** Put an M8 nut and thread locker in the back of the 96-tooth gear. Wheel goes in from the front, gear from behind. Hold the gear and turn the wheel clockwise until snug. It should spin freely with no side play.
4. **Crank gear.** Put an M8 nut in the 72-tooth side. Thread the 124 mm rod through until 20 mm sticks out past the nut. Add thread locker.
5. **Clutch disc.** Glue one felt ring to the disc. Drop the crank gear in from the gear side, meshing with the wheel gear. Put an M8 nut and thread locker in the disc's front pocket and screw it down the rod from the front. Hold the gear and tighten by hand.
6. **Governor gear.** Glue an M8 nut into the small gear's pocket and let it dry. Stand it on its bearing, nut side down.
7. **Idle gear.** Add the 49 mm rod, then the 64-tooth gear with its long nose first, then the 2.6 mm spacer.
8. **Grease.** Put a thin film of PTFE grease on the teeth. Keep grease off the felt and the drum.

> [!WARNING]
> **Thread locker is not optional on the clutch disc.** Cranking turns that joint in the direction that loosens it.
>
> **The governor gear goes in before the 64-tooth gear.** Its hub won't fit past it afterward.

## Part 4: Close the frame

1. Push four M5 x 60 screws through the front plate and stand a standoff on each.
2. Lower the rear plate straight down, guiding the shafts into their bearings. Turn the wheel gently until the gears mesh.
3. Tighten the M5 nuts crosswise, just snug.
4. Turn the clutch disc by hand. It should move smoothly all the way round. If it binds, find out why before going on.

## Part 5: Governor

![Back of the puller with the lid off: rotor, three flyweights and drum.](renders/back.png)

1. **Load the flyweights.** Glue an M8 nut in each pocket, flush or below. Glue a felt pad to each outer curve at the nut end. Weigh all three and sand the heavy ones until they match within 0.2 g.
2. **Hang them.** Use three M3 x 16 screws, with thread locker on the last few turns. Stop before the screws pinch. Each flyweight must swing under its own weight.
3. **Speed springs.** Drop a small spring in each side well, then an M3 x 16 screw through it into the hub. Turn all three until the heads sit 2.7 mm below the curve. No thread locker here, since these get adjusted.
4. **Fit the rotor.** Push the second M8 x 70 bolt through the rotor and the 3 mm spacer, with thread locker on its middle. Slide them in from the back. Reach in at the side, hold the small gear against the rear bearing, and turn the rotor clockwise until snug.
5. Spin the rotor. The pads must clear the drum.
6. Fit the lid with three M3 x 10 screws.

## Part 6: Crank and clutch

1. Press the M5 lock nut into the back of the crank arm. Fit the handle with an M5 x 60 screw, then back off until it spins freely.
2. Stack over the clutch hub in this order: crank arm, loose felt ring, pressure plate with its pockets facing out, three large springs, spring plate.
3. Turn on the M8 lock nut until each spring is 21 mm long.

## Part 7: Roller arm

1. Slide the ninth 608 onto the arm's stub. Hold it with the small cap and the M3 x 12 screw, which cuts its own thread. Stop when snug.
2. Hang the arm on its post with the large cap and an M3 x 10 screw. It must swing freely.
3. Squeeze the last large spring and tuck it between the arm and the shelf.

## Part 8: Mount and set up

1. Line the two filament eyes up with the die and fix the feet to the board with six wood screws.
2. **Check the clutch.** Hold the wheel and push the handle. The arm should slip smoothly at about 4 N, roughly 400 g on a luggage scale. Back the lock nut off half a turn if it grabs.
3. **Set the speed.** Mark the wheel with a dot. Crank counterclockwise at about 80 RPM and count wheel turns for one minute. Aim for 10, which is 1.26 m/min.
4. To change it, turn the rotor until a speed screw shows through the hole on top of the drum. Turn all three the same amount, a quarter turn at a time. In is faster, about 4% per half turn.

## Part 9: Tests

Do these with store-bought filament before connecting the extruder. Write down every result.

| # | Test | Target |
|---|---|---|
| T1 | Wheel turns per minute while cranking at 70, 80, 90 and 100 RPM | All within 3% of each other |
| T2 | Same, while pulling against a luggage scale at 0, 2, 5 and 8 N | All within 3% |
| T3 | Drum temperature after 5, 10 and 20 minutes | Below 45 °C, else stop |
| T4 | Clutch slip force before and after T3 | Within 15% |
| T5 | Pull harder until the filament slips on the wheel | Record the force |
| T6 | Inspect gear teeth, pads and all screws | No cracks, nothing loose |

Then connect the extruder and measure diameter with calipers every 30 cm.

## Calculated speed holding

Diameter goes as 1/√(pull speed) at constant flow, so a 5% speed error is about 2.5% in diameter, or 0.044 mm.

| Change | Speed | Diameter (1.75 mm) |
|---|---|---|
| Clutch torque ±30% | ±2.4% | ∓0.022 mm |
| Pull force 0 to 8 N | +0.4 to -0.7% | -0.004 to +0.006 mm |
| Felt friction 0.2 to 0.4 | +2.3 to -1.2% | -0.020 to +0.010 mm |
| Governor bearing drag 0.5 to 4 mN·m | +0.8 to -2.1% | -0.007 to +0.019 mm |
| Random mixes of these (4,000) | | 95% within ±0.035 mm |
| Everything at its worst together | -5.6 to +7.0% | +0.051 to -0.058 mm |

The target is ±0.05 mm. This covers pull speed only. Surging from the extruder and any wobble in the tire add to it. If the hand drops below 60 RPM, the governor can't help and the filament gets thicker.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Wheel speed follows the crank | Cranking under 60 RPM, or the clutch isn't slipping | Crank faster; loosen the clutch nut half a turn |
| Never reaches 10 wheel turns per minute | Thick grease in the governor bearings, or clutch too loose | Oil the bearings; tighten the clutch nut half a turn |
| Speed drifts during a run | Drum warming, or a speed screw moving | Let it cool; check the three heads sit at equal depth |
| Governor buzzes or shakes | Flyweights not matched | Weigh and sand them again |
| Filament slips on the wheel | Weak roller spring or a dusty tire | Clean the tire; check the spring is seated |
| Filament has flats | Still soft at the roller | Move the puller farther from the die |
