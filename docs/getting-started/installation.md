# Installation

SMFlow runs on Windows and macOS. One installer gives you the editor, the `smflow` CLI, and the
simulator, and the installed copy updates itself when a new release is published.

## Download

Get the installer for your machine from
[Releases](https://github.com/state-machine-flow/SMFlow-Public/releases) or
[smflow.co/download](https://smflow.co/download):

| Machine | Installer |
|---|---|
| Windows 10 / 11 (x64) | `SMFlow-win-Setup.exe` |
| Mac with Apple Silicon (M1 and later) | `SMFlow-osx-arm64-Setup.pkg` |
| Mac with an Intel processor | `SMFlow-osx-x64-Setup.pkg` |

Not sure which Mac you have? Apple menu › **About This Mac**: the **Chip** line says Apple M1, M2,
and so on for Apple Silicon; a **Processor** line naming Intel means Intel. Each Mac installer only
ever updates to the build for its own processor.

Each release also carries a portable `.zip` per platform, if you would rather not run an installer.

## Windows

Run `SMFlow-win-Setup.exe`. It installs for your user account — no administrator rights needed — and
starts SMFlow when it finishes.

Windows SmartScreen may warn that the app is from an unrecognized publisher. Choose **More info ›
Run anyway**.

## macOS

Open the `.pkg` and follow the installer. SMFlow is installed to `/Applications/SMFlow.app`.

The installer is not yet notarized by Apple, so macOS blocks it the first time:

1. Open the `.pkg`. macOS says it cannot be opened — click **Done** (or **OK**).
2. Open **System Settings › Privacy & Security**, scroll to **Security**, and click **Open Anyway**
   next to the message about `SMFlow-…-Setup.pkg`.
3. Confirm, and the installer runs.

This is needed once per download. Updates installed from inside SMFlow do not ask again.

## Install the tools your target needs

SMFlow compiles your flow to C++, then hands it to the toolchain for your board. Those toolchains are
not bundled. When you pick a target whose tools are missing, a strip under the toolbar says what is
needed; click **Install tools…**, or open **Settings › Tools** at any time.

| Targets | Needs | Installed by |
|---|---|---|
| Arduino boards (Uno, Nano, Mega), ESP32, RP2040, STM32 | Arduino CLI, plus the board's core | **Settings › Tools** — one click each |
| STM32 flashing over DFU or SWD | STM32CubeProgrammer | Download from ST; Settings › Tools links to it |
| Simulator and Linux targets | A host C++ compiler | You — see below |

**Host C++ compiler.** On Windows, install MinGW-w64 (`g++`) or Visual Studio with the C++ workload.
On macOS, run `xcode-select --install` in Terminal for Apple's command line tools, which include
`clang++`.

SMFlow also finds tools you installed yourself — on your `PATH`, or on a Mac in Homebrew
(`/opt/homebrew/bin`, `/usr/local/bin`) or MacPorts (`/opt/local/bin`).

## USB boards on a Mac

A board plugged in over USB appears as `/dev/cu.usbserial-…` or `/dev/cu.usbmodem…`. Boards with a
CH340 USB chip — most Arduino Nano clones — work with the driver built into current macOS. If a
board does not appear at all, try another cable: many USB cables carry power only.

Many Nano clones still have the older bootloader. If an upload fails with *not in sync*, choose the
`atmega328-nano-old` target (Arduino Nano, pre-2018 bootloader) and deploy again.

## Verifying the install

Open `samples/basics/not-gate` and press **F5** to run it in the simulator.

From a terminal, `smflow targets` lists the targets your installation supports. The installer does not
put `smflow` on your `PATH`; see [the CLI](../guide/cli.md#where-it-is) for where it is.
