# Hardware

![Open-loop prototype](../docs/images/prototype.jpg)

*Open-loop prototype on Veroboard, before the feedback network was added.*

## Schematic

![Schematic](../docs/images/schematic.png)

Redrawn from the design documents with `tools/draw_schematic.py`. Part values follow the design stage; see the table below for what changed between stages.

## Component changes between project stages

Some parts were swapped as the project progressed, so values differ between the three stage reports.

| Item | Preliminary / design | Simulation | Final report |
|---|---|---|---|
| Switching frequency | 62.5 kHz | 10 kHz | 62.5 kHz (10 kHz used for open-loop tests) |
| MOSFET | IRLZ44N | IRFZ44N (LTSpice library) | IRLZ44N |
| Freewheeling diode | 1N5404 | 1N4148 | 1N5404 in BOM; SB560 Schottky datasheet cited |
| Feedback Zener | 5.1 V | 1N750 (4.7 V) | 5.1 V in text; 4.7 V in safety note |
| Load | 47 Ω, 10 W | 10 Ω | 47 Ω, then 10 Ω |

## Connections

| From | To | Note |
|---|---|---|
| Arduino D9 | IR2110 HIN | PWM |
| IR2110 LIN, SD, COM, VSS | Ground | Low-side channel unused |
| IR2110 VCC / VDD | 12 V / 5 V | Driver and logic supplies |
| IR2110 HO | MOSFET gate, via resistor | |
| IR2110 VS | MOSFET source (switch node) | |
| 1 µF capacitor | VB to VS | Bootstrap |
| Bootstrap diode | VCC to VB | |
| MOSFET drain | +12 V | |
| 1N5404 | Ground (anode) to switch node (cathode) | Freewheeling |
| 7.7 mH inductor | Switch node to output | |
| 47 µF | Output to ground | |
| 15 kΩ / 10 kΩ | Output to ground | Feedback divider, ratio 0.4 |
| 1 kΩ | Divider tap to A0 | Limits clamp current |
| Zener | A0 to ground | Over-voltage clamp |

Arduino ground and power ground join at a single point.

Parts and estimated costs: [bom.csv](bom.csv) (PKR 3,220 total).
