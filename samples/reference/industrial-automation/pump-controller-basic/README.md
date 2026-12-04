# Pump Controller (Basic)

The smallest useful version of [`pump-controller`](../pump-controller/README.md): 8 nodes showing only the core control idea.

## How it works

A single **Hysteresis** node (direction `falling`, on 35, off 55) turns the pump on when the pressure or level falls to 35 and off once it rises above 55. The demand is ANDed with the AUTO switch and with NOT overload before driving `PumpContactor`.

Everything else in the full sample (alarms, latches, timers, extra modes) is deliberately left out.

## Try it

```bash
smflow validate pump-controller-basic.smflow
smflow test pump-controller-basic.smflow
smflow build pump-controller-basic.smflow --target opta
```

Pin bindings for Opta, Raspberry Pi Pico and the simulator are in `pump-controller-basic.iomap` (a subset of the full sample's).
