# Power Window Controller (basic)

The smallest version of the [power-window-controller](../power-window-controller/README.md) sample: hold-to-run up/down with an up/down interlock and a motor-stall cut-off.

## How it reads

1. **Compare ≥ 10 A** → the motor has stalled (end of travel or obstruction); **NOT** gives "not stalled".
2. **Up AND NOT Down** → up never fights down (down wins).
3. Each direction **AND not stalled** → **MotorUp** / **MotorDown**.

The full sample adds the protections and extra modes a production unit needs; start here, then open the full version.

## Run it

```
smflow validate power-window-controller-basic.smflow
smflow test power-window-controller-basic.smflow
smflow build power-window-controller-basic.smflow --target rp2040-pico
```
