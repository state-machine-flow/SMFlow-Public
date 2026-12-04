# Temperature Controller (Basic)

The smallest useful version of [`temperature-controller`](../temperature-controller/README.md): 8 nodes showing only the core control idea.

## How it works

A **Hysteresis** node (direction `falling`, on 58, off 60) asks for heat at 58 C or below and drops it above 60 C. An **In Range** node (-10..150 C) checks the probe: `inRange` permits heating and `outOfRange` drives `AlarmOutput`. `EnableSwitch` gates the heater.

Everything else in the full sample (alarms, latches, timers, extra modes) is deliberately left out.

## Try it

```bash
smflow validate temperature-controller-basic.smflow
smflow test temperature-controller-basic.smflow
smflow build temperature-controller-basic.smflow --target opta
```

Pin bindings for Opta, Raspberry Pi Pico and the simulator are in `temperature-controller-basic.iomap` (a subset of the full sample's).
