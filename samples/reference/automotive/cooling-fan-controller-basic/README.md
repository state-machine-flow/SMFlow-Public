# Cooling Fan Controller (basic)

The smallest version of the [cooling-fan-controller](../cooling-fan-controller/README.md) sample: coolant temperature drives one fan through a hysteresis switch, with an ignition/engine-running interlock.

## How it reads

1. **Ignition AND EngineRun** → the fan is allowed to run.
2. **Hysteresis** (on 88 °C, off below 83 °C) → the engine is hot; the 5 °C dead band stops the fan cycling.
3. **AND** of the two → **Select** 100 % / 0 % → **Fan1Pwm**.

The full sample adds the protections and extra modes a production unit needs; start here, then open the full version.

## Run it

```
smflow validate cooling-fan-controller-basic.smflow
smflow test cooling-fan-controller-basic.smflow
smflow build cooling-fan-controller-basic.smflow --target rp2040-pico
```
