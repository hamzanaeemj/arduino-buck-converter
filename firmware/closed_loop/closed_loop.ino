/*
 * Closed-loop buck converter, Arduino Uno (ATmega328P)
 *
 *   D9 (OC1A) -> IR2110 HIN        62.5 kHz PWM
 *   A0        <- output divider    15k / 10k, Zener clamped
 *
 * PI voltage-mode control at 2 kHz.
 */
#include <Arduino.h>
#include "pi_controller.h"

const uint8_t PWM_PIN = 9;
const uint8_t FB_PIN = A0;

constexpr float TARGET_VOLTAGE = 5.0f;  // change to set the output (only 5 V bench-tested)
static_assert(TARGET_VOLTAGE >= 0.0f && TARGET_VOLTAGE <= 9.0f, "Target must be 0-9 V");
const int TARGET_ADC = voltsToAdcTarget(TARGET_VOLTAGE);

const float KP = 0.25f;        // duty counts per ADC count
const float KI = 0.05f;        // duty counts per ADC count, per sample
const float DUTY_MIN = 0.0f;
const float DUTY_MAX = 220.0f; // ~86 %, leaves off-time to recharge the bootstrap capacitor

const unsigned long SAMPLE_INTERVAL_US = 500;  // 2 kHz

PiController controller(KP, KI, DUTY_MIN, DUTY_MAX);
unsigned long lastControlTime = 0;

// Timer1: 8-bit fast PWM, non-inverting on OC1A, no prescaler.
// f = 16 MHz / 256 = 62.5 kHz
void setupPwm() {
  pinMode(PWM_PIN, OUTPUT);
  TCCR1A = 0;
  TCCR1B = 0;
  TCNT1 = 0;
  OCR1A = 0;
  TCCR1A = _BV(COM1A1) | _BV(WGM10);
  TCCR1B = _BV(WGM12) | _BV(CS10);
}

void setup() {
  setupPwm();
  pinMode(FB_PIN, INPUT);
  delay(100);  // let the supply rails settle
}

void loop() {
  const unsigned long now = micros();
  if (now - lastControlTime < SAMPLE_INTERVAL_US) return;
  lastControlTime = now;

  const float error = static_cast<float>(TARGET_ADC - analogRead(FB_PIN));
  OCR1A = static_cast<uint8_t>(controller.update(error));
}
