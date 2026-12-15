# Power-stage design

Design point: 12 V in, 5 V / 1.5 A out, 62.5 kHz. Run `python3 tools/design_calc.py` to reproduce.

## Ripple and conduction mode

| Quantity | Expression | Value | Design limit |
|---|---|---|---|
| Duty cycle | Vout / Vin | 0.417 | |
| Inductor ripple | (Vin − Vout)·D / (L·f) | 6.1 mA pp | ≤ 50 mA |
| Output ripple (ideal, no ESR) | ΔI / (8·f·C) | 0.26 mV pp | ≤ 15 mV |
| CCM boundary | ΔI / 2 | 3 mA | |
| LC corner frequency | 1 / (2π√LC) | 265 Hz | |

L = 7.7 mH and C = 47 µF are far above the minimums (0.93 mH, 0.8 µF). They were chosen partly for availability. A smaller inductor would reduce size and winding loss and speed up the response.

## Estimated losses at 5 V, 1.5 A (design stage, 1N5404 diode)

| Element | Loss (W) |
|---|---|
| Diode conduction | 1.02 |
| Inductor winding (assumed DCR) | 0.16 |
| MOSFET switching (100 ns assumed) | 0.06 |
| MOSFET conduction | 0.04 |
| Gate drive | 0.04 |
| **Total** | **1.31** |

Estimated efficiency = Pout / (Pout + Ploss) = 7.5 / 8.81 ≈ **85 %**. This is a calculation, not a measurement, and excludes the Arduino and driver supply. A Schottky diode would cut the dominant diode term substantially. Slow gate transitions from a large gate resistor would increase switching loss well above this.

## Control

```mermaid
flowchart TD
  S[Set up Timer1 and ADC, wait 100 ms] --> T{500 µs elapsed?}
  T -- no --> T
  T -- yes --> R[Read A0]
  R --> E[error = target − reading]
  E --> I[Integrate and clamp to 0–220]
  I --> D[duty = Kp·error + integral, clamp to 0–220]
  D --> W[Write OCR1A]
  W --> T
```

* Kp = 0.25, Ki = 0.05 per sample (100 s⁻¹ at 2 kHz).
* Gains were started from a Ziegler–Nichols oscillation test and then adjusted by hand.
* Feedback resolution is 12.2 mV of output per ADC count.
* The target is 409 counts, or 5.00 V nominal.
