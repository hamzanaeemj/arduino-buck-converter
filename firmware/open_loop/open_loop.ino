/*
 * Open-loop test sketch: fixed duty cycle, 10 kHz PWM on D9.
 * Used to validate the gate driver and power stage before adding feedback.
 * Requires the TimerOne library.
 */
#include <TimerOne.h>

#define DUTY_CYCLE 0.8
#define DUTY_VAL (uint16_t)((float)DUTY_CYCLE * 1023)

void setup() {
  Timer1.initialize(100);     // period in microseconds -> 10 kHz
  Timer1.pwm(9, DUTY_VAL);    // duty range 0-1023
}

void loop() {}
