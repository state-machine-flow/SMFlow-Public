# Wiper Controller (basic)

The smallest version of the [wiper-controller](../wiper-controller/README.md) sample: low-speed wiping with park run-down: when the stalk is switched off the motor keeps running until the blades reach the park position.

## How it reads

1. **NOT ParkSwitch** → the blades are somewhere on the glass.
2. **Low OR not parked** → keep wiping until parked.
3. **AND Ignition** → **WiperMotorLow**.

The full sample adds the protections and extra modes a production unit needs; start here, then open the full version.

## Run it

```
smflow validate wiper-controller-basic.smflow
smflow test wiper-controller-basic.smflow
smflow build wiper-controller-basic.smflow --target rp2040-pico
```
