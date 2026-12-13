# The web portal

The controller can serve a few read-only web pages of its shared variables: a maintenance view that
any browser on the same network can open, with no app and no SCADA package. You choose which
variables each page shows; SMFlow writes the pages; you can supply a stylesheet to make them look the
way you want.

The portal is part of the free tier. Pages and entries are not nodes, so they do not count toward the
node limit.

## What it is, and what it is not

A page is a title and a list of sections, each a list of entries: a shared variable, a label, and
optionally a unit and a number format. The controller fills in the values when a browser asks for the
page, so what you see is the program's state at that moment. A page can refresh itself every few
seconds. `/api/vars` returns the same values as JSON.

It is **read-only**: there are no forms, no buttons and no way to change a value from a browser. It
has **no login and no encryption**. The portal is for a trusted local network, exactly as Modbus TCP
is. Do not put a controller serving it on a network you do not trust.

Pages carry no JavaScript, and the portal serves none, so a page updates by reloading, not live.

## Laying out pages in the editor

Open the **Web** tab, after the task tabs. Every project has one, because the simulator can preview a
portal without any hardware.

1. Press **Add web portal** in the properties panel. The project gets a home page, `/`, titled after
   the project.
2. The left panel lists the pages and the shared variables a page can show — `bool`, `int32`,
   `uint32`, `float32` and `float64`. Click a variable to put it on the selected page, after the
   selected entry. A page shows each variable at most once.
3. Click anything in the outline in the middle to edit it on the right:
   - **a page**: its title, its route (the path a browser asks for; `/static` and `/api` are
     reserved), and how often it refreshes itself;
   - **a section**: its heading, or none;
   - **an entry**: its label, unit and format. The format is a To Text template: `{0.0}` shows one
     decimal place, `{0}` none.

The outline shows each value at the preview value you set on the Display tab, or at the variable's
initial value. It is an outline, not the page: the page is HTML, styled by your stylesheet, and only a
browser shows it.

Every change is one step of undo, and everything the tab does can also be done by an AI assistant
through the MCP server (`set_web_portal`, `set_web_page`, `set_web_server`, and their removals).

## Previewing in a browser

Press **Preview in browser**. The editor starts the simulator, if it is not already running, and opens
the portal it serves at `127.0.0.1`. The pages show simulated values, and update while the simulation
runs: press **Run** in the simulator window. A paused simulation serves nothing, just as a board that
is not scanning serves nothing.

From the command line, run `smflow simulate` and type `web` to get the portal's address. It is
served while the simulation is stepped.

## Styling the pages

Name a **static folder** in the Web tab's properties: a folder beside the project file. Its files are
served under `/static/`. A file named `site.css` in it replaces the built-in stylesheet on every page.

To style against live values, keep the simulator running, edit `site.css`, press **Restart** in the
simulator window, and reload the page in the browser. The address stays the same across a restart.

What a stylesheet may rely on is the **markup contract**. Every page declares the contract version it
follows with `<meta name="smf-markup" content="1">`. Anything below changes only with a new version,
announced in the release notes.

| Selector | Meaning |
|---|---|
| `body.smf-portal` | every page |
| `.smf-header`, `.smf-project`, `.smf-nav` | the banner: the project name and the list of pages |
| `.smf-nav a[aria-current=page]` | the link to the page being shown |
| `main.smf-page[data-route="/status"]` | one particular page |
| `.smf-section` | a section; its heading, if it has one, is its `h2` |
| `.smf-entry` | one variable |
| `#smf-var-<Name>` | one particular variable, by its shared-variable name |
| `.smf-entry[data-type=bool]`, `[data-type=int]`, `[data-type=float]` | entries by kind |
| `.smf-entry[data-state=true]`, `[data-state=false]` | a boolean's value (booleans only) |
| `.smf-label`, `.smf-value`, `.smf-unit` | the parts of an entry |
| `.smf-footer`, `.smf-build` | the footer, and the build identity in it |

A value is shown exactly as a To Text node would produce it: `true` or `false` for a boolean, digits
for an integer, and for a float the format's number of decimal places (two by default), with `nan`
for not-a-number and `ovf` when it is too large to show.

The build identity in the footer is eight hex digits that change whenever anything the portal shows
changes. Two controllers showing the same identity serve the same portal.

### Static files

Besides `site.css`, the static folder can hold images, icons and fonts: `.css .gif .ico .jpg .png
.svg .txt .woff2`. Scripts are refused. File names must use plain URL characters (`A–Z a–z 0–9 - _ .
~`). A file can be up to 16 KB, and the folder up to 48 KB, because all of it is built into the
firmware.

## Serving the portal from a board

The portal is served by an Arduino Mega 2560 with a WIZnet Ethernet controller — a W5100 or W5500
shield. Other boards refuse a web server for now, though their projects can still preview the portal
in the simulator.

Declare the controller as you would for Modbus TCP (**Settings → Peripherals**, with its MAC and either
a static address or DHCP), then, on the Web tab with that board as the target, press **Serve
through** it. The settings are:

| Setting | Default | Meaning |
|---|---|---|
| Ethernet controller | — | The controller that serves it. If the project also serves Modbus TCP, both must use the same one. |
| Port | 80 | The TCP port browsers connect to. |
| Octets per scan | 128 | The most the portal sends or receives in one scan. This is what bounds what serving a page adds to scan time. |
| Most browsers at once | every connection left | A lower limit, if you want one. |

In the project's `.iomap` these are a `web` section per target:

```json
"web": {
  "atmega2560-mega": { "controller": "Eth", "port": 80, "octetsPerTick": 128 }
}
```

### How many browsers at once

A WIZnet controller has a fixed number of connections in hardware — a W5100 has four — and everything
on the network uses them: the DHCP client takes one, and a Modbus TCP server takes two. The portal
gets every connection that is left, and the Web tab says how many that is.

| On a W5100 | Browsers at once |
|---|---|
| The portal alone, static address | 4 |
| The portal alone, DHCP | 3 |
| The portal and Modbus TCP, DHCP | 1 |

A browser opens several connections at once — one for the page, others for the stylesheet and
images. When the portal gets just one, SMFlow builds the stylesheet into each page instead of
linking it, so a page is never shown unstyled; images and fonts in the static folder are reported as a
warning, because the browser may find the one connection busy and give up on them.

### What it does to the scan

Serving a page never makes the scan wait on the network. The portal moves at most *octets per scan* in
each scan, and starts a send without waiting for it to finish. A page of a few hundred bytes therefore
takes a few scans to send, and a slow or vanished browser costs no more than a fast one.

Each response's values are one moment: they are copied together when the request is accepted, so a
page never mixes values from two scans.

## The sample

[`samples/applications/web-portal-tank`](../../samples/applications/web-portal-tank/) is a tank
monitor on a Mega 2560 with a W5100 shield: two analog sensors, a high-level switch and an alarm lamp,
served as two pages with a stylesheet of its own.
