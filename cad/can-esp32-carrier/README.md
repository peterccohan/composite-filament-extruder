# CAN / ESP32 carrier board, rev 2

A printed base that replaces the breadboard for the ESP32 and the SN65HVD230 CAN transceiver. Header pins drop through slots, and 20 AWG solid-core wire lies in channels on the underside and is soldered to the pins in open trenches. Not printed or tested yet.

![Two views of the 75 by 60 mm board. Top: two 15-pin slots for the ESP32, a notch for the USB plug, a 4-pin slot for the transceiver, M3 holes and zip-tie slots. Underside: rounded wire channels joining the ESP32 pins to the transceiver pins, and two channels leaving the edge for the 5 V input.](../../docs/img/can-esp32-carrier.png)

## Check before printing the full board

- **Transceiver header:** the slot takes 4 pins. A CJMCU-230 has 6 in one row (it adds CANH and CANL) and won't fit.
- **Pin order:** with the module parts-up and its header on the left, the pins must read CRX, CTX, GND, 3V3 from top to bottom. If only RX and TX are swapped, swap GPIO21 and GPIO22 in the sketch. If the power pins are at the other end, change the routing first.
- **ESP32:** drawn for a 30-pin DOIT DevKit V1 with rows 25.4 mm apart. Some clones are 22.86 mm. The coupon tests both.
- **Wire:** solid core, about 1.8 mm across the insulation. Set `CHANNEL_W_MM` from the coupon groove that holds it.

## Files

| File | What it is |
|---|---|
| `can_esp32_carrier.py` | CadQuery source. Checks channel clearance, prints the wire cut list, writes to `out/`. |
| `can_esp32_carrier.step` / `.stl` | The board. |
| `fit_coupon.step` / `.stl` | Test print: ESP32 row spacing and channel widths 1.9 to 2.5 mm. |

## Wire cut list (20 AWG solid)

| Connection | Cut length |
|---|---|
| D22 to CRX | 40 mm |
| D21 to CTX | 25 mm |
| 3V3 to 3V3 | 35 mm |
| GND (right row) to GND | 65 mm |
| 5 V input to VIN | 120 mm |
| 5 V input to GND (left row) | 135 mm |

Strip 5 mm at each header pin. The two 5 V leads include about 100 mm past the board edge. CANH and CANL leave from the transceiver's own terminal.

## Print

- STLs are already flipped: channels up, no supports. 0.2 mm layers, 3 walls, 20 % infill.
- PETG is the better choice for soldering. PLA works if each joint takes under about 3 s.
- Don't use a carbon-fiber filament. The fibers can conduct, and bare pins touch the plastic.
