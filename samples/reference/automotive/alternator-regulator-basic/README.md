# Alternator Voltage Regulator (basic)

The smallest version of the [alternator-regulator](../alternator-regulator/README.md) sample: battery voltage drives the field coil with a two-level bang-bang regulator.

## How it reads

1. **Compare < 14.15 V** sets, **Compare > 14.25 V** resets a **Set/Reset** latch: boost the field when low, back off when high.
2. **Select** 80 % / 20 % field duty from the latch.
3. **Select** on Ignition → 0 % with the key off → **FieldPwm**.

The full sample adds the protections and extra modes a production unit needs; start here, then open the full version.

## Run it

```
smflow validate alternator-regulator-basic.smflow
smflow test alternator-regulator-basic.smflow
smflow build alternator-regulator-basic.smflow --target rp2040-pico
```
