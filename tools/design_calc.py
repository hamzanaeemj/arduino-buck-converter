#!/usr/bin/env python3
"""Reproduce the power-stage numbers in docs/design.md (standard library only)."""
VIN, VOUT, IOUT, FSW = 12.0, 5.0, 1.5, 62_500
L, C = 7.7e-3, 47e-6

d = VOUT / VIN
ripple_i = (VIN - VOUT) * d / (L * FSW)
ripple_v = ripple_i / (8 * FSW * C)          # capacitive term only, ESR ignored
f_lc = 1 / (2 * 3.141592653589793 * (L * C) ** 0.5)

losses = {
    "MOSFET conduction": 0.041,
    "MOSFET switching": 0.5 * VIN * IOUT * 100e-9 * FSW,  # tr + tf = 100 ns
    "Gate drive": 48e-9 * VIN * FSW,                      # Qg = 48 nC
    "Diode conduction": 1.02,
    "Inductor winding": 0.16,                             # assumed DCR
}
p_out = VOUT * IOUT
p_loss = sum(losses.values())

print(f"Duty cycle          {d:.3f}")
print(f"Inductor ripple     {ripple_i * 1e3:.2f} mA pp")
print(f"Output ripple       {ripple_v * 1e3:.2f} mV pp (ideal)")
print(f"LC corner           {f_lc:.0f} Hz")
for name, watts in losses.items():
    print(f"{name:<20}{watts:.3f} W")
print(f"Estimated efficiency {100 * p_out / (p_out + p_loss):.1f} %")
