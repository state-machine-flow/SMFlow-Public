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
```

## The pages

| Route | Title | Shows |
|---|---|---|
| `/` | Tank | **Levels**: `TankLevel` (V, two decimals), `HighLevel`. **Environment**: `Temperature` (V, two decimals). Refreshes every 5 s. |
| `/status` | Controller status | **Ethernet**: `EthernetControllerOk`, `EthernetAddressed` |

The sensors are shown in volts, as the analog inputs read them: scale them in the graph if you want
centimetres and degrees. The two status variables on `/status` belong to the Ethernet controller —
whether the shield answered as the part the project declares, and whether DHCP has leased it an
address. They are on a page of their own so the home page stays about the tank.

## The stylesheet

`web/site.css` replaces the built-in stylesheet. It is plain CSS against the portal's markup
contract: a coloured banner, the sections as cards, and booleans as coloured badges instead of the
words `true` and `false`. One rule shows how to pick out a single variable:

```css
#smf-var-HighLevel[data-state=true] .smf-value { background: #c0392b; }
```

## Trying it without the board

Open the project in the editor, go to the **Web** tab and press **Preview in browser**. The simulator
serves the same pages at `127.0.0.1`; press **Run** in the simulator window and set the inputs there
to watch the values change. Edit `web/site.css`, press **Restart**, and reload the page.

## Hardware

An **Arduino Mega 2560** (or an Elegoo Mega 2560 R3) with a **W5100 Ethernet shield**.

| What | Where | Note |
|---|---|---|
| Level sensor | A0 | 0–5 V |
| Temperature sensor | A1 | 0–5 V |
| High-level switch | D2 | To ground when the tank is high; the internal pull-up holds it high otherwise |
| Alarm lamp | D8 | An LED and a resistor is enough |
| Ethernet controller | `spi0`, CS on **D10** | Through the ICSP header, as on any Mega shield |
| SD card chip select | **D4** | Deselected at startup |

The shield gets its address from **DHCP**. Find it in your router's lease list, or declare the
controller's `EthernetIpAddress` status variable and show it on a display. The MAC is set in `project.iomap`, and must be unique on your
network.

With DHCP holding one of the W5100's four connections, the portal gets the other three, so a browser
can fetch the page and its stylesheet at the same time.

## Building it

The Ethernet library is not bundled with the AVR core: install it from **Settings → Tools** in the
editor, or with `arduino-cli lib install "Ethernet"`. Then:

```
smflow validate samples/applications/web-portal-tank/project.smflow
smflow build    samples/applications/web-portal-tank/project.smflow --target atmega2560-mega
```

## Security

The portal has no login and no encryption. It is for a trusted local network, as Modbus TCP is.
