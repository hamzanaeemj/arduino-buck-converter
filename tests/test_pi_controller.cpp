#include <cassert>
#include <cstdio>
#include "../firmware/closed_loop/pi_controller.h"

int main() {
  assert(voltsToAdcTarget(5.0f) == 409);

  PiController a(0.25f, 0.05f, 0.0f, 220.0f);
  assert(a.update(100.0f) == 30.0f);  // 25 (P) + 5 (I)

  // Output and integrator saturate at the upper limit...
  PiController b(0.25f, 0.05f, 0.0f, 220.0f);
  float out = 0.0f;
  for (int i = 0; i < 10000; ++i) out = b.update(409.0f);
  assert(out == 220.0f);
  // ...and recover immediately when the error reverses (no wind-up).
  assert(b.update(-100.0f) < 220.0f);

  // Never goes below the lower limit.
  PiController c(0.25f, 0.05f, 0.0f, 220.0f);
  assert(c.update(-500.0f) == 0.0f);

  std::puts("All PI controller tests passed");
  return 0;
}
