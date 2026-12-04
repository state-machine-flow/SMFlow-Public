# Seat Climate Controller (basic)

The smallest version of the [seat-climate-controller](../seat-climate-controller/README.md) sample: seat temperature drives the heater through a falling-direction hysteresis switch, only for an occupied seat with the ignition on.

## How it reads

1. **Ignition AND SeatOccupied** → heating is allowed.
2. **Hysteresis (falling)**: on at or below 35 °C, off above 38 °C.
3. **AND** → **Select** 65 % / 0 % → **HeaterPwm**.

The full sample adds the protections and extra modes a production unit needs; start here, then open the full version.

## Run it

```
smflow validate seat-climate-controller-basic.smflow
smflow test seat-climate-controller-basic.smflow
smflow build seat-climate-controller-basic.smflow --target rp2040-pico
```
