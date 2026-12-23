# Hand-Cranked Constant-Speed Puller (v1)

**Status:** designed, not printed or tested yet.

Pulls filament from the extruder at a steady speed while I turn a crank by hand. It replaces the motorized puller idea, so it needs no third motor or driver.

![Front view: crank and slip clutch at the front, pull wheel with a sprung bearing roller above it, filament passing between them.](renders/front.png)

## How it works

1. **Crank faster than needed.** The crank arm sits between two felt rings. When it gets ahead of the gears, it slips, so the gears only ever get a limited torque.
2. **The gears step the speed up 18:1** (72:16, then 64:16) to the governor on the back.
3. **The governor brakes.** Three weighted arms swing outward as they spin and rub felt pads on a drum. The faster they spin, the harder they brake, so the speed settles.
4. **The gears step the speed down 6:1** (96:16) to the 40 mm pull wheel.

![See-through view of the gear train between the two plates.](renders/geartrain.png)

![Back view with the drum lid off, showing the three flyweights.](renders/back.png)

![Exploded view of every part.](renders/exploded.png)
