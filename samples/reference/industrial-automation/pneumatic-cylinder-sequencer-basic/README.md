# Pneumatic Cylinder Sequencer (Basic)

The smallest useful version of [`pneumatic-cylinder-sequencer`](../pneumatic-cylinder-sequencer/README.md): 9 nodes showing only the core control idea.

## How it works

Start (only accepted at home) sets the **extend** latch; reaching `ExtendedSensor` clears it. A 1.5 s TON on `ExtendedSensor` is the dwell; when it finishes it sets the **retract** latch, which clears when the rod is back at `RetractedSensor`.

Everything else in the full sample (alarms, latches, timers, extra modes) is deliberately left out.

## Try it

```bash
smflow validate pneumatic-cylinder-sequencer-basic.smflow
smflow test pneumatic-cylinder-sequencer-basic.smflow
smflow build pneumatic-cylinder-sequencer-basic.smflow --target opta
```

Pin bindings for Opta, Raspberry Pi Pico and the simulator are in `pneumatic-cylinder-sequencer-basic.iomap` (a subset of the full sample's).
