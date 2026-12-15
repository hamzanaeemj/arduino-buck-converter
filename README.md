# Closed-Loop DC-DC Buck Converter

[![CI](../../actions/workflows/ci.yml/badge.svg)](../../actions/workflows/ci.yml)
![Platform](https://img.shields.io/badge/platform-Arduino%20Uno-00979D)
![License](https://img.shields.io/badge/license-MIT-blue)

A 12 V buck converter with digital PI voltage control, designed, simulated, built and tested from scratch. An ATmega328P drives a high-side N-channel MOSFET through an IR2110 at 62.5 kHz and holds the output at 5 V.

![Prototype](docs/images/prototype.jpg)
*Open-loop stage of the build.*

## Highlights

* **Register-level PWM:** Timer1 configured directly for 62.5 kHz fast PWM.
* **2 kHz PI loop** with integrator anti-windup and a duty limit that protects bootstrap refresh.
* **High-side gate drive** using a bootstrapped IR2110.
* **Analysis → LTSpice → hardware**, with the three compared on the same duty sweep.
* **Unit-tested control code** and CI that compiles the firmware.

## Results

| Target | Result | Status |
|---|---|---|
| Output error ≤ 0.1 V | 0.03 V worst case at 5 V, up to about 0.5 A | ✅ Met in tested range |
| Output current ≥ 1 A | Tested to about 0.5 A | ⏳ Not demonstrated |
| Ripple < 50 mV pp | 160 mV pp measured | ❌ Not met |
| Efficiency ≥ 85 % | About 85 % estimated | ⏳ Not measured |
| Fast transient response | Not captured | ⏳ Not measured |

Details and scope captures: [docs/testing.md](docs/testing.md).

## Circuit

![Schematic](docs/images/ltspice_schematic.png)

See also the block diagram:

```mermaid
flowchart LR
  VIN[12 V] --> Q[IRLZ44N] --> SW((switch node)) --> L[7.7 mH] --> OUT[5 V out]
  D[1N5404] --> SW
  OUT --> C[47 µF]
  OUT --> FB[Divider + Zener clamp] --> MCU[Arduino Uno: PI]
  MCU --> DRV[IR2110] --> Q
```

## Quick start

1. Wire the board as in [hardware/README.md](hardware/README.md).
2. Open `firmware/closed_loop/closed_loop.ino` in the Arduino IDE and upload to an Uno.
3. Power up with a 0.5 A current limit and a 47 Ω, 10 W load, then check for 5 V.

Run the tests on a PC:

```bash
g++ -std=c++11 tests/test_pi_controller.cpp -o pi_test && ./pi_test
```

> ⚠️ There is no over-current protection, soft start or fault shutdown. Use a current-limited supply.

## Repository layout

| Folder | Contents |
|---|---|
| `firmware/` | Closed-loop and open-loop sketches |
| `tests/` | Host unit tests for the controller |
| `hardware/` | Wiring and bill of materials |
| `simulation/` | LTSpice schematic and waveforms |
| `docs/` | Design calculations and test results |
| `data/`, `tools/` | Measurement data and scripts |

## What I would improve next

* Improve input decoupling right at the MOSFET to cut the input-rail spikes.
* Use a low-drop Schottky freewheeling diode, the largest loss with a standard rectifier.
* Check gate resistor value and switch-node ringing; consider a snubber.
* Add current sensing, over-current protection and soft start.
* Capture load-step response and full-load efficiency.

## Team

EE-313 Power Electronics, Complex Engineering Problem.

| Member | Main areas |
|---|---|
| Abdul Muiz | Control firmware, project management |
| Hassan Nadeem | Hardware assembly, gate drive |
| Hamza Naeem Janjua | LTSpice simulation |
| Huzaim Ali Khan | Research, component selection, documentation |

## License

[MIT](LICENSE)
