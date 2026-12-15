// Hardware-independent PI controller, so it can be unit-tested on a PC.
#pragma once

class PiController {
 public:
  PiController(float kp, float ki, float outMin, float outMax)
      : kp_(kp), ki_(ki), outMin_(outMin), outMax_(outMax), integral_(0.0f) {}

  // Call once per sample period. Ki is expressed per sample.
  float update(float error) {
    integral_ = clamp(integral_ + ki_ * error);  // anti-windup
    return clamp(kp_ * error + integral_);
  }

 private:
  float clamp(float x) const {
    return x > outMax_ ? outMax_ : (x < outMin_ ? outMin_ : x);
  }

  const float kp_, ki_, outMin_, outMax_;
  float integral_;
};

// ADC count expected at a given output voltage (15k/10k divider, 5 V reference).
constexpr int voltsToAdcTarget(float volts) {
  return static_cast<int>((volts * 0.4f / 5.0f) * 1023.0f);
}
