# LTSpice simulation

Switched model, fixed duty, 10 kHz, 10 Ω load.

![Schematic](../docs/images/ltspice_schematic.png)

| Inductor current | Output ripple |
|---|---|
| ![](../docs/images/sim_inductor_ripple.png) | ![](../docs/images/sim_output_ripple.png) |

![Start-up](../docs/images/sim_startup.png)

## Differences from the hardware

| Part | Simulation | Hardware design |
|---|---|---|
| MOSFET | IRFZ44N | IRLZ44N |
| Freewheeling diode | 1N4148 (small-signal) | 1N5404 |
| Zener | 1N750 (4.7 V) | 5.1 V in BOM |
| PWM frequency | 10 kHz | 62.5 kHz (closed loop) |

Because of the diode substitution, treat simulated voltage drops as indicative only.

The IR2110 is not bundled with LTSpice and must be imported as a third-party model.
