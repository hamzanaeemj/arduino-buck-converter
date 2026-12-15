# Testing and results

## Open loop (10 kHz)

![Open-loop comparison](images/open_loop_comparison.png)

Data: [open_loop.csv](../data/open_loop.csv). The shortfall from D·Vin grows from 0.62 V to 1.09 V as duty rises. A diode drop alone would *shrink* with duty, since the diode conducts for (1 − D) of each cycle. Load-dependent resistive drops (MOSFET, winding, wiring) are a likely contributor. The load resistance for this test was not recorded.

## Closed loop (62.5 kHz, 5 V target)

Baseline: 12 V input, 47 Ω load.

| Disturbance | Before | After |
|---|---|---|
| Input 10 V | 4.99 V | 4.98 V |
| Input 7 V | 4.99 V | 4.98 V |
| Load 47 Ω | 4.99 V | 4.99 V |
| Load 10 Ω (about 0.5 A) | 4.99 V | 4.97 V |

## Oscilloscope captures

| Output (160 mV pp) | PWM, 62.5 kHz |
|---|---|
| ![](images/scope_output_ripple.jpg) | ![](images/scope_pwm.jpg) |
| **Switch node ringing** | **Input rail spikes** |
| ![](images/scope_switch_node.jpg) | ![](images/scope_input_noise.jpg) |

## Limits of these measurements

* Ripple was captured DC-coupled at 1 V/div, too coarse to resolve millivolt ripple. Re-measure AC-coupled, with 20 MHz bandwidth limit and a short ground spring.
* The DC readout on the output capture appears lower than the 4.99 V in the table. Cross-check with a calibrated meter.
* Load above about 0.5 A, efficiency, temperature rise and transient response have no recorded measurements.
