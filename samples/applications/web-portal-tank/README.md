# A tank monitor with its own web pages

A tank's level and temperature sensors and its high-level switch, on an Arduino Mega 2560 with a
W5100 Ethernet shield, served as two web pages any browser on the network can open. The switch also
lights an alarm lamp.

The pages are not part of the flow. The graph writes ordinary shared variables; the portal says which
of them each page shows, how they are labelled, and where. The [web portal guide](../../../docs/guide/web-portal.md)
covers all of it; this sample is the short version.

## What it does

```
LevelIn       (A0) ──► [TankLevel]
TemperatureIn (A1) ──► [Temperature]
FloatSwitch   (D2) ──► [HighLevel]
              └──────► AlarmLamp (D8)
[DrainOpen]        ──► DrainValve (D9)   (writable from the portal)
```

## The pages

| Route | Title | Shows |
|---|---|---|
| `/` | Tank | **Levels**: `TankLevel` (V, two decimals), `HighLevel`. **Environment**: `Temperature` (V, two decimals). **Controls**: `DrainOpen` (writable `true`/`false` toggle). |
| `/status` | Controller status | **Ethernet**: `EthernetControllerOk`, `EthernetAddressed` |

The sensors are shown in volts, as the analog inputs read them: scale them in the graph if you want
centimetres and degrees. The two status variables on `/status` belong to the Ethernet controller —
whether the shield answered as the part the project declares, and whether DHCP has leased it an
address. They are on a page of their own so the home page stays about the tank.

## The stylesheet and script

`web/site.css` replaces the built-in stylesheet. It is plain CSS against the portal's markup
contract: a coloured banner, the sections as cards, and booleans as coloured badges instead of the
words `true` and `false`. One rule shows how to pick out a single variable:

```css
#smf-var-HighLevel[data-state=true] .smf-value { background: #c0392b; }
```

`web/site.js` is served as `/static/site.js` and loaded automatically by every page. It polls
`/api/vars` every 2 seconds to update values in place without a full-page reload and draws a
client-side SVG sparkline of recent `TankLevel` readings.

## Trying it without the board

Open the project in the editor, go to the **Web** tab and press **Preview in browser**. The simulator
serves the same pages at `127.0.0.1`; press **Run** in the simulator window and adjust `LevelIn`,
`TemperatureIn`, or `FloatSwitch` there to watch the values and sparkline change (or click `DrainOpen`'s
`true`/`false` buttons in the browser to drive `DrainValve`). Edit `web/site.css` or `web/site.js`, press **Restart**, and reload the page.

## Hardware

You can build this sample for either an **Arduino Mega 2560** (wired Ethernet) or an **ESP32-S3** (on-board Wi-Fi SoftAP).

### Option A: Arduino Mega 2560 + W5100 Ethernet shield

| What | Where | Note |
|---|---|---|
| Level sensor | A0 | 0–5 V |
| Temperature sensor | A1 | 0–5 V |
| High-level switch | D2 | To ground when the tank is high; the internal pull-up holds it high otherwise |
| Alarm lamp | D8 | An LED and a resistor is enough |
| Ethernet controller | `spi0`, CS on **D10** | Through the ICSP header, as on any Mega shield |
| SD card chip select | **D4** | Deselected at startup |

The shield uses the static IP configured in `web-portal-tank.iomap` (`192.168.4.245`).

### Option B: ESP32-S3 (Wi-Fi SoftAP)

| What | Where | Note |
|---|---|---|
| Level sensor | GPIO1 | 0–3.3 V (ADC1) |
| Temperature sensor | GPIO3 | 0–3.3 V (ADC1) |
| High-level switch | GPIO4 | Internal pull-up |
| Alarm lamp | GPIO2 | An LED and a resistor is enough |
| Wi-Fi interface | `wifi0` | SoftAP SSID `SMFlow-Tank` at `http://192.168.4.1/` |

## Building it

For Mega 2560, the Ethernet library is not bundled with the AVR core: install it from **Settings → Tools** in the
editor, or with `arduino-cli lib install "Ethernet"`. Then:

```
smflow validate samples/applications/web-portal-tank/web-portal-tank.smflow
smflow build    samples/applications/web-portal-tank/web-portal-tank.smflow --target atmega2560-mega
smflow build    samples/applications/web-portal-tank/web-portal-tank.smflow --target esp32-s3
```

## Security

The portal has no login and no encryption. It is for a trusted local network, as Modbus TCP is.
