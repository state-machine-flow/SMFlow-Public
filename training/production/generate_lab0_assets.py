#!/usr/bin/env python3
"""Generate high-resolution (1920x1080) diagram and presentation graphics for Lab 0.
Backfills diagram/terminal/report slots in training/lab-00-concepts/images/
and generates video production slides in training/production/lab-00-assets/.
"""

import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent.parent
LAB0_IMAGES = ROOT / "training" / "lab-00-concepts" / "images"
PROD_ASSETS = ROOT / "training" / "production" / "lab-00-assets"

PROD_ASSETS.mkdir(parents=True, exist_ok=True)
LAB0_IMAGES.mkdir(parents=True, exist_ok=True)

# Theme Palette (Dark - matching SMFlow canvas & editor)
DARK_BG = (24, 24, 27)          # #18181b
DARK_PANEL = (39, 39, 42)       # #27272a
DARK_PANEL_2 = (49, 49, 54)     # #313136
DARK_PANEL_ACCENT = (30, 41, 59)# #1e293b
DARK_BORDER = (63, 63, 70)      # #3f3f46
DARK_BORDER_LIGHT = (82, 82, 91)# #52525b
TEXT_WHITE = (244, 244, 245)    # #f4f4f5
TEXT_MUTED = (161, 161, 170)    # #a1a1aa
TEXT_FAINT = (113, 113, 122)    # #71717a

ACCENT_ORANGE = (234, 88, 12)   # #ea580c (SMFlow Brand)
ACCENT_BLUE = (56, 189, 248)    # #38bdf8
ACCENT_GREEN = (34, 197, 94)    # #22c55e
ACCENT_YELLOW = (250, 204, 21)  # #facc15
ACCENT_RED = (239, 68, 68)      # #ef4444
ACCENT_PURPLE = (192, 132, 252) # #c084fc

# Code Syntax Highlighting colors
CODE_BG = (30, 30, 30)          # VS Code Dark
CODE_BORDER = (50, 50, 50)
SYN_KW = (86, 156, 214)         # Blue
SYN_TYPE = (78, 201, 176)       # Teal
SYN_STR = (206, 145, 120)       # Brown/Orange
SYN_NUM = (181, 206, 168)       # Light Green
SYN_COMM = (106, 153, 85)       # Green
SYN_FUNC = (220, 220, 170)      # Yellow
SYN_TEXT = (212, 212, 212)
SYN_HL_BG = (45, 60, 80)        # Blue tint line highlight

# Light Theme (for Terminal / specific docs)
LIGHT_BG = (248, 249, 251)
LIGHT_PANEL = (255, 255, 255)
LIGHT_BORDER = (218, 222, 229)
LIGHT_INK = (17, 24, 39)
LIGHT_MUTED = (100, 116, 139)

def safe_save(im, p):
    import time
    p = Path(p)
    for attempt in range(5):
        try:
            im.save(p, "PNG")
            return
        except OSError:
            time.sleep(0.3)
    im.save(p, "PNG")

def get_font(name_list, size):
    for n in name_list:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    return ImageFont.load_default()


    for n in name_list:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    return ImageFont.load_default()

BOLD_FONTS = ["seguisb.ttf", "SegoeUI-Semibold.ttf", "DejaVuSans-Bold.ttf", "arialbd.ttf"]
REG_FONTS = ["segoeui.ttf", "DejaVuSans.ttf", "arial.ttf"]
MONO_FONTS = ["consola.ttf", "DejaVuSansMono.ttf", "cour.ttf"]
MONO_BOLD = ["consolab.ttf", "DejaVuSansMono-Bold.ttf"]


# -------------------------------------------------------------
# 1. 0.02 scan-diagram.png (The Scan Cycle)
# -------------------------------------------------------------
def make_scan_diagram(out_paths):
    im = Image.new("RGB", (1920, 1080), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 48)
    f_sub = get_font(REG_FONTS, 26)
    f_box_h = get_font(BOLD_FONTS, 32)
    f_box_desc = get_font(REG_FONTS, 22)
    f_badge = get_font(MONO_BOLD, 20)
    f_loop = get_font(BOLD_FONTS, 24)

    # Title & Subtitle
    d.text((120, 80), "THE SCAN CYCLE", fill=TEXT_WHITE, font=f_title)
    d.text((120, 145), "Every scan is an atomic, pure-function evaluation: read once, evaluate, write once.", fill=TEXT_MUTED, font=f_sub)

    # 4 Main Phase Boxes in center
    bw, bh = 860, 125
    bx = 320
    start_y = 230
    gap = 42

    phases = [
        ("1. Snapshot Inputs", "Read physical copper inputs once into memory (IO image). Mid-scan pin changes ignored.", "ONCE PER TICK", ACCENT_BLUE),
        ("2. Run Due Tasks", "Execute tasks due this tick in priority order to completion. Single-threaded, zero preemption.", "PRIORITY ORDER", ACCENT_ORANGE),
        ("3. Commit Outputs", "Write output struct values to physical copper pins once. Only the final value reaches hardware.", "ONCE PER TICK", ACCENT_GREEN),
        ("4. Diagnostics & Accounting", "Measure scan execution duration, record budget overruns and deadline misses.", "OBSERVED", ACCENT_PURPLE),
    ]

    for i, (p_title, p_desc, p_badge, p_color) in enumerate(phases):
        py = start_y + i * (bh + gap)
        # Card
        d.rounded_rectangle([bx, py, bx + bw, py + bh], radius=16, fill=DARK_PANEL, outline=DARK_BORDER, width=2)
        # Left color bar
        d.rounded_rectangle([bx, py, bx + 12, py + bh], radius=4, fill=p_color)
        
        # Title
        d.text((bx + 35, py + 26), p_title, fill=TEXT_WHITE, font=f_box_h)
        # Badge
        bbox = f_badge.getbbox(p_badge)
        bw_badge = (bbox[2] - bbox[0]) + 24
        d.rounded_rectangle([bx + bw - bw_badge - 30, py + 26, bx + bw - 30, py + 56], radius=6, fill=DARK_BG, outline=p_color, width=1)
        d.text((bx + bw - bw_badge - 18, py + 30), p_badge, fill=p_color, font=f_badge)

        # Desc
        d.text((bx + 35, py + 74), p_desc, fill=TEXT_MUTED, font=f_box_desc)

        # Down arrow between boxes
        if i < len(phases) - 1:
            ay = py + bh
            arrow_mid_x = bx + bw // 2
            d.line([(arrow_mid_x, ay + 6), (arrow_mid_x, ay + gap - 6)], fill=TEXT_FAINT, width=4)
            d.polygon([(arrow_mid_x, ay + gap), (arrow_mid_x - 8, ay + gap - 14), (arrow_mid_x + 8, ay + gap - 14)], fill=TEXT_FAINT)

    # Return loop on the right
    last_py = start_y + 3 * (bh + gap) + bh // 2
    top_py = start_y + bh // 2
    loop_x = bx + bw + 150

    d.line([(bx + bw, last_py), (loop_x, last_py)], fill=ACCENT_ORANGE, width=4)
    d.line([(loop_x, last_py), (loop_x, top_py)], fill=ACCENT_ORANGE, width=4)
    d.line([(loop_x, top_py), (bx + bw + 10, top_py)], fill=ACCENT_ORANGE, width=4)
    d.polygon([(bx + bw + 4, top_py), (bx + bw + 20, top_py - 10), (bx + bw + 20, top_py + 10)], fill=ACCENT_ORANGE)

    # Label on loop
    d.rounded_rectangle([loop_x - 140, 520, loop_x + 140, 580], radius=8, fill=DARK_PANEL, outline=ACCENT_ORANGE, width=2)
    d.text((loop_x - 120, 536), "Wait for next tick", fill=TEXT_WHITE, font=f_loop)

    for p in out_paths:
        safe_save(im, p)


# -------------------------------------------------------------
# 2. 0.03 snapshot-timing.png (Snapshot Timing: Mid-Scan Change)
# -------------------------------------------------------------
def make_snapshot_timing(out_paths):
    im = Image.new("RGB", (1920, 1080), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 48)
    f_sub = get_font(REG_FONTS, 26)
    f_track = get_font(BOLD_FONTS, 26)
    f_annot = get_font(REG_FONTS, 22)
    f_mono = get_font(MONO_BOLD, 22)
    f_mono_s = get_font(MONO_FONTS, 20)
    f_callout = get_font(BOLD_FONTS, 24)

    # Header
    d.text((120, 80), "WHY A MID-SCAN CHANGE ISN'T SEEN", fill=TEXT_WHITE, font=f_title)
    d.text((120, 145), "Inputs are snapshotted at scan boundaries. Logic evaluates the snapshot, never the live wire.", fill=TEXT_MUTED, font=f_sub)

    # Diagram area
    ox = 380
    w = 1380
    # Two scans: Scan N (0ms to 10ms), Scan N+1 (10ms to 20ms)
    t0_x = ox
    t1_x = ox + w // 2
    t2_x = ox + w
    pin_toggle_x = ox + int(w * 0.10)  # 2ms into Scan N

    # Timeline header & boundaries
    y_time = 240
    d.line([(ox - 40, y_time), (ox + w + 40, y_time)], fill=DARK_BORDER, width=2)
    
    # Boundary marks
    for tx, label, ms in [(t0_x, "Scan Boundary N", "0 ms"), (t1_x, "Scan Boundary N+1", "10 ms"), (t2_x, "Scan Boundary N+2", "20 ms")]:
        d.line([(tx, y_time - 15), (tx, 860)], fill=ACCENT_ORANGE, width=3)
        d.text((tx - 80, y_time - 50), label, fill=ACCENT_ORANGE, font=f_mono)
        d.text((tx - 30, y_time - 25), ms, fill=TEXT_MUTED, font=f_mono_s)

    # Track 1: Physical Pin (Hardware)
    y_pin = 360
    d.text((100, y_pin + 10), "PHYSICAL PIN", fill=TEXT_WHITE, font=f_track)
    d.text((100, y_pin + 42), "(Copper wire)", fill=TEXT_MUTED, font=f_annot)

    # Pin waveform: LOW until 2ms, then goes HIGH
    d.line([(ox, y_pin + 50), (pin_toggle_x, y_pin + 50)], fill=ACCENT_BLUE, width=5)
    d.line([(pin_toggle_x, y_pin + 50), (pin_toggle_x, y_pin + 10)], fill=ACCENT_YELLOW, width=5)
    d.line([(pin_toggle_x, y_pin + 10), (t2_x, y_pin + 10)], fill=ACCENT_BLUE, width=5)
    d.text((ox + 20, y_pin + 60), "LOW (0)", fill=TEXT_MUTED, font=f_mono_s)
    d.text((pin_toggle_x + 30, y_pin - 20), "HIGH (1)", fill=ACCENT_BLUE, font=f_mono_s)

    # Pulse marker at 2ms
    d.circle((pin_toggle_x, y_pin + 10), 8, fill=ACCENT_YELLOW, outline=TEXT_WHITE, width=2)
    # Callout for pin change
    d.rounded_rectangle([pin_toggle_x - 10, y_pin - 85, pin_toggle_x + 320, y_pin - 35], radius=8, fill=DARK_PANEL, outline=ACCENT_YELLOW, width=2)
    d.text((pin_toggle_x + 10, y_pin - 75), "Pin toggles at 2 ms (mid-scan)", fill=TEXT_WHITE, font=f_mono_s)

    # Track 2: Input Snapshot Buffer (Memory)
    y_snap = 520
    d.text((100, y_snap + 10), "INPUT SNAPSHOT", fill=TEXT_WHITE, font=f_track)
    d.text((100, y_snap + 42), "(smflow::ReadInputs)", fill=TEXT_MUTED, font=f_annot)

    # Snapshot value: LOW during Scan N! Transitions to HIGH at 10ms!
    d.line([(ox, y_snap + 50), (t1_x, y_snap + 50)], fill=ACCENT_RED, width=5)
    d.line([(t1_x, y_snap + 50), (t1_x, y_snap + 10)], fill=ACCENT_GREEN, width=5)
    d.line([(t1_x, y_snap + 10), (t2_x, y_snap + 10)], fill=ACCENT_GREEN, width=5)
    
    d.text((ox + 180, y_snap + 65), "SNAPSHOT = 0 (Captured at 0 ms)", fill=ACCENT_RED, font=f_mono)
    d.text((t1_x + 180, y_snap - 20), "SNAPSHOT = 1 (Captured at 10 ms)", fill=ACCENT_GREEN, font=f_mono)

    # Track 3: Logic Evaluation (Graph execution)
    y_logic = 680
    d.text((100, y_logic + 10), "LOGIC EVALUATION", fill=TEXT_WHITE, font=f_track)
    d.text((100, y_logic + 42), "(Task execution)", fill=TEXT_MUTED, font=f_annot)

    # Logic blocks
    d.rounded_rectangle([ox + 40, y_logic, t1_x - 40, y_logic + 70], radius=10, fill=DARK_PANEL, outline=ACCENT_RED, width=2)
    d.text((ox + 90, y_logic + 20), "Reads 0 ms snapshot (0) -> IGNORES PIN CHANGE", fill=ACCENT_RED, font=f_callout)

    d.rounded_rectangle([t1_x + 40, y_logic, t2_x - 40, y_logic + 70], radius=10, fill=DARK_PANEL, outline=ACCENT_GREEN, width=2)
    d.text((t1_x + 90, y_logic + 20), "Reads 10 ms snapshot (1) -> REACTS HERE", fill=ACCENT_GREEN, font=f_callout)

    # Bottom Banner
    d.rounded_rectangle([120, 890, 1800, 990], radius=14, fill=DARK_PANEL, outline=ACCENT_ORANGE, width=2)
    d.text((160, 925), "KEY TAKEAWAY: One scan is a pure function of inputs + state. Mid-scan noise cannot race the logic.", fill=TEXT_WHITE, font=f_sub)

    for p in out_paths:
        safe_save(im, p)


# -------------------------------------------------------------
# 3. 0.05 tick-gcd.png (Two Tasks, One Tick - GCD Rule)
# -------------------------------------------------------------
def make_tick_gcd(out_paths):
    im = Image.new("RGB", (1920, 1080), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 48)
    f_sub = get_font(REG_FONTS, 26)
    f_track = get_font(BOLD_FONTS, 28)
    f_mono = get_font(MONO_BOLD, 22)
    f_mono_s = get_font(MONO_FONTS, 18)
    f_callout = get_font(BOLD_FONTS, 24)

    # Header
    d.text((120, 80), "TWO TASKS, ONE TICK: GCD SCHEDULING", fill=TEXT_WHITE, font=f_title)
    d.text((120, 145), "Scheduler rate is GCD of all declared periods. Zero drift, zero rounding, exact timing.", fill=TEXT_MUTED, font=f_sub)

    ox = 380
    w = 1400
    max_ms = 50
    px_per_ms = w / max_ms

    y_tick = 300
    y_task1 = 470
    y_task2 = 640

    # 1. Base Tick Line (5ms ticks)
    d.text((80, y_tick + 10), "SCHEDULER TICK", fill=ACCENT_YELLOW, font=f_track)
    d.text((80, y_tick + 45), "GCD(10, 25) = 5 ms", fill=TEXT_MUTED, font=f_mono)

    d.line([(ox, y_tick + 30), (ox + w, y_tick + 30)], fill=DARK_BORDER_LIGHT, width=3)
    for ms in range(0, max_ms + 1, 5):
        tx = ox + int(ms * px_per_ms)
        d.line([(tx, y_tick + 10), (tx, y_tick + 50)], fill=ACCENT_YELLOW, width=3)
        d.text((tx - 15, y_tick + 58), f"{ms}ms", fill=TEXT_MUTED, font=f_mono_s)
        # Background vertical grid lines
        d.line([(tx, y_tick + 90), (tx, 760)], fill=DARK_PANEL, width=1)

    # 2. Task A: 10 ms period
    d.text((80, y_task1 + 10), "TASK A (10 ms)", fill=ACCENT_BLUE, font=f_track)
    d.text((80, y_task1 + 45), "Fires at 0, 10, 20, 30, 40, 50...", fill=TEXT_MUTED, font=f_mono)

    d.line([(ox, y_task1 + 30), (ox + w, y_task1 + 30)], fill=DARK_BORDER, width=2)
    for ms in range(0, max_ms + 1, 10):
        tx = ox + int(ms * px_per_ms)
        # Fire pulse box
        d.rounded_rectangle([tx - 18, y_task1, tx + 18, y_task1 + 60], radius=6, fill=ACCENT_BLUE, outline=TEXT_WHITE, width=2)
        d.text((tx - 12, y_task1 + 18), "RUN", fill=DARK_BG, font=f_mono_s)

    # 3. Task B: 25 ms period
    d.text((80, y_task2 + 10), "TASK B (25 ms)", fill=ACCENT_ORANGE, font=f_track)
    d.text((80, y_task2 + 45), "Fires at 0, 25, 50...", fill=TEXT_MUTED, font=f_mono)

    d.line([(ox, y_task2 + 30), (ox + w, y_task2 + 30)], fill=DARK_BORDER, width=2)
    for ms in range(0, max_ms + 1, 25):
        tx = ox + int(ms * px_per_ms)
        # Fire pulse box
        d.rounded_rectangle([tx - 24, y_task2, tx + 24, y_task2 + 60], radius=6, fill=ACCENT_ORANGE, outline=TEXT_WHITE, width=2)
        d.text((tx - 16, y_task2 + 18), "RUN", fill=DARK_BG, font=f_mono_s)

    # Bottom Code & Result Card
    d.rounded_rectangle([120, 800, 1800, 990], radius=16, fill=DARK_PANEL, outline=DARK_BORDER, width=2)
    d.text((160, 830), "REAL GENERATED CODE (main.cpp):", fill=ACCENT_ORANGE, font=f_callout)
    d.text((160, 875), "constexpr std::uint64_t kTickMs = 5;", fill=ACCENT_YELLOW, font=f_mono)
    d.text((160, 915), "if (elapsedMs % 10u == 0) { TaskA(io); }", fill=ACCENT_BLUE, font=f_mono)
    d.text((160, 945), "if (elapsedMs % 25u == 0) { TaskB(io); }", fill=ACCENT_ORANGE, font=f_mono)

    d.text((1050, 875), "✓ Both tasks hit exact target periods", fill=ACCENT_GREEN, font=f_callout)
    d.text((1050, 915), "✓ No rounding error, no accumulative drift", fill=ACCENT_GREEN, font=f_callout)
    d.text((1050, 955), "✓ Tick rate never guessed or silently defaulted", fill=TEXT_WHITE, font=f_callout)

    for p in out_paths:
        safe_save(im, p)


# -------------------------------------------------------------
# 4. 0.09 io-binding.png (Logical Names, Per-Target Bindings)
# -------------------------------------------------------------
def make_io_binding(out_paths):
    im = Image.new("RGB", (1920, 1080), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 48)
    f_sub = get_font(REG_FONTS, 26)
    f_card_h = get_font(BOLD_FONTS, 30)
    f_card_sub = get_font(REG_FONTS, 20)
    f_mono = get_font(MONO_BOLD, 24)
    f_mono_s = get_font(MONO_FONTS, 20)
    f_callout = get_font(BOLD_FONTS, 24)

    # Header
    d.text((120, 80), "LOGICAL NAMES, PER-TARGET HARDWARE BINDINGS", fill=TEXT_WHITE, font=f_title)
    d.text((120, 145), "The visual graph never references a physical pin. Bindings live in a table beside the graph.", fill=TEXT_MUTED, font=f_sub)

    # Left: Visual Graph Node Card
    gx, gy, gw, gh = 120, 320, 480, 420
    d.rounded_rectangle([gx, gy, gx + gw, gy + gh], radius=16, fill=DARK_PANEL, outline=ACCENT_BLUE, width=3)
    d.text((gx + 40, gy + 35), "GRAPH SIDE (Constant)", fill=ACCENT_BLUE, font=f_card_h)
    d.text((gx + 40, gy + 75), "Target-agnostic logical resource", fill=TEXT_MUTED, font=f_card_sub)

    # Node rendering inside
    nx, ny, nw, nh = gx + 50, gy + 140, 380, 180
    d.rounded_rectangle([nx, ny, nx + nw, ny + nh], radius=12, fill=DARK_PANEL_2, outline=DARK_BORDER, width=2)
    d.text((nx + 30, ny + 30), "Digital Input", fill=TEXT_MUTED, font=f_mono_s)
    d.text((nx + 30, ny + 65), "StopButton", fill=TEXT_WHITE, font=f_card_h)
    # Output port circle
    d.circle((nx + nw - 20, ny + nh // 2), 12, fill=ACCENT_ORANGE, outline=TEXT_WHITE, width=2)
    d.text((nx + nw - 95, ny + nh // 2 - 12), "value", fill=TEXT_MUTED, font=f_mono_s)
    
    d.text((gx + 40, gy + gh - 60), "Never rewritten when board changes", fill=ACCENT_GREEN, font=f_callout)

    # Center: Arrow Fanout Hub
    cx = gx + gw + 100
    cy = gy + gh // 2
    d.text((cx - 40, cy - 80), "BINDING TABLE", fill=TEXT_WHITE, font=f_card_h)
    d.text((cx - 30, cy - 45), ".iomap / hardware.h", fill=TEXT_MUTED, font=f_mono_s)

    # Right: 3 Target Cards
    tx = 1220
    targets = [
        ("Arduino Opta", "Terminal I2", "Terminal optoisolated digital input", ACCENT_YELLOW, 250),
        ("Raspberry Pi Pico", "GP17 (gpio17)", "3.3V LVCMOS GPIO header pin", ACCENT_PURPLE, 470),
        ("Host Simulator", "virtual.StopButton", "In-memory testpoint & stdin stimulus", ACCENT_GREEN, 690),
    ]

    for t_name, t_pin, t_desc, t_col, ty in targets:
        tw, th = 580, 150
        d.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=14, fill=DARK_PANEL, outline=DARK_BORDER, width=2)
        d.rounded_rectangle([tx, ty, tx + 10, ty + th], radius=4, fill=t_col)

        d.text((tx + 30, ty + 24), t_name, fill=TEXT_WHITE, font=f_card_h)
        d.text((tx + 30, ty + 68), t_pin, fill=t_col, font=f_mono)
        d.text((tx + 30, ty + 105), t_desc, fill=TEXT_MUTED, font=f_card_sub)

        # Connecting line from graph to target
        target_in_y = ty + th // 2
        d.line([(gx + gw, cy), (tx - 10, target_in_y)], fill=t_col, width=3)
        d.polygon([(tx - 4, target_in_y), (tx - 16, target_in_y - 8), (tx - 16, target_in_y + 8)], fill=t_col)

    # Bottom takeaway
    d.rounded_rectangle([120, 890, 1800, 990], radius=14, fill=DARK_PANEL, outline=ACCENT_ORANGE, width=2)
    d.text((160, 925), "Deploying to a different controller takes 5 minutes: rebind pins, compile, flash.", fill=TEXT_WHITE, font=f_sub)

    for p in out_paths:
        safe_save(im, p)


# -------------------------------------------------------------
# 5. 0.10 targets-cli.png (smflow targets Terminal)
# -------------------------------------------------------------
def make_targets_cli(out_paths):
    # Light theme per spec: "Terminal, 18pt, running `smflow targets` with the full list visible. Light terminal theme."
    im = Image.new("RGB", (1920, 1080), LIGHT_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 24)
    f_mono = get_font(MONO_FONTS, 21)
    f_mono_b = get_font(MONO_BOLD, 22)
    f_prompt = get_font(MONO_BOLD, 22)

    # Window Card
    m = 60
    d.rounded_rectangle([m, m, 1920 - m, 1080 - m], radius=16, fill=LIGHT_PANEL, outline=LIGHT_BORDER, width=2)

    # Window Header / Title Bar
    d.rounded_rectangle([m, m, 1920 - m, m + 55], radius=16, fill=(241, 245, 249))
    d.line([(m, m + 55), (1920 - m, m + 55)], fill=LIGHT_BORDER, width=1)
    # Window traffic lights
    d.circle((m + 30, m + 28), 7, fill=(239, 68, 68))
    d.circle((m + 55, m + 28), 7, fill=(245, 158, 11))
    d.circle((m + 80, m + 28), 7, fill=(34, 197, 94))
    d.text((m + 115, m + 16), "Terminal — smflow targets", fill=LIGHT_MUTED, font=f_title)

    # Terminal Content
    cx = m + 40
    cy = m + 80

    # Prompt
    d.text((cx, cy), "$ smflow targets", fill=(15, 23, 42), font=f_prompt)
    cy += 40

    targets_text = [
        ("portable", "placeholder hardware layer and host scan loop (default)"),
        ("simulator", "virtual IO and a simulated clock (1 ms resolution)"),
        ("linux-x64", "native Linux executable for x86-64, self-contained, no runtime"),
        ("linux-arm64", "native Linux executable for ARM64 (Raspberry Pi, industrial gateways)"),
        ("opta", "Arduino Opta firmware (STM32H747XI, 8 in, 4 relays, Ethernet)"),
        ("rp2040-pico", "Raspberry Pi Pico firmware (dual Cortex-M0+ at 133 MHz, 26 GPIO)"),
        ("rp2040-nano-connect", "Arduino Nano RP2040 Connect firmware with WiFi/IMU"),
        ("esp32-s3", "ESP32-S3 firmware (dual Xtensa LX7, 512KB SRAM, WiFi/BLE)"),
        ("heltec-lora32-v3", "Heltec WiFi LoRa 32 V3 (ESP32-S3 + SX1262 LoRa transceiver)"),
        ("atmega328-uno", "Arduino Uno R3 firmware (ATmega328P, 16 MHz, 2KB SRAM)"),
        ("atmega328-nano", "Arduino Nano firmware (ATmega328P, 16 MHz, 2KB SRAM)"),
        ("atmega2560-mega", "Arduino Mega 2560 firmware (ATmega2560, 54 digital IO, 16 analog)"),
    ]

    for name, desc in targets_text:
        d.text((cx + 20, cy), name.ljust(22), fill=(180, 83, 9), font=f_mono_b)
        d.text((cx + 310, cy), desc, fill=(51, 65, 85), font=f_mono)
        cy += 36

    # Bottom note
    cy += 20
    d.line([(cx, cy), (1920 - m - 40, cy)], fill=LIGHT_BORDER, width=1)
    cy += 25
    d.text((cx + 20, cy), "Hardware profiles declare physical pins, timers, ADC resolution, and buses as data, not code.", fill=LIGHT_MUTED, font=f_mono)
    cy += 30
    d.text((cx + 20, cy), "$ _", fill=(15, 23, 42), font=f_prompt)

    for p in out_paths:
        safe_save(im, p)


# -------------------------------------------------------------
# 6. 0.12 build-report.png (The Build Report)
# -------------------------------------------------------------
def make_build_report(out_paths):
    im = Image.new("RGB", (1920, 1080), CODE_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 24)
    f_mono = get_font(MONO_FONTS, 21)
    f_mono_b = get_font(MONO_BOLD, 22)
    f_callout = get_font(BOLD_FONTS, 24)

    # Window Frame
    m = 50
    d.rounded_rectangle([m, m, 1920 - m, 1080 - m], radius=14, fill=(37, 37, 38), outline=CODE_BORDER, width=2)
    
    # Title bar
    d.rounded_rectangle([m, m, 1920 - m, m + 50], radius=14, fill=(45, 45, 48))
    d.circle((m + 25, m + 25), 7, fill=(239, 68, 68))
    d.circle((m + 50, m + 25), 7, fill=(245, 158, 11))
    d.circle((m + 75, m + 25), 7, fill=(34, 197, 94))
    d.text((m + 110, m + 14), "build-report.txt — SMFlow Compiler Output", fill=TEXT_MUTED, font=f_title)

    cx = m + 50
    cy = m + 75

    lines = [
        ("======================================================================", SYN_COMM, False),
        ("                     SMFlow Compiler Build Report                     ", SYN_FUNC, True),
        ("======================================================================", SYN_COMM, False),
        ("Target:           portable", SYN_TEXT, False),
        ("Compiler Version: 0.9.0", SYN_TEXT, False),
        ("Project:          Lab 01 - Solution (format v4)", SYN_TEXT, False),
        ("", SYN_TEXT, False),
        ("----------------------------------------------------------------------", SYN_COMM, False),
        (" Tasks", SYN_STR, True),
        ("----------------------------------------------------------------------", SYN_COMM, False),
        ("  Task        Period      Nodes   Ops   State Size", SYN_KW, True),
        ("  --------------------------------------------------------------------", SYN_COMM, False),
        ("  main        10 ms       4       0     0 B         ", SYN_NUM, False),
        ("  --------------------------------------------------------------------", SYN_COMM, False),
        ("  Total: 1 task(s), 4 node(s), 0 operation(s), 0 B state", SYN_TEXT, False),
        ("", SYN_TEXT, False),
        ("----------------------------------------------------------------------", SYN_COMM, False),
        (" Target Resources & Execution Analysis", SYN_STR, True),
        ("----------------------------------------------------------------------", SYN_COMM, False),
        ("  Resource                 Value                     Status", SYN_KW, True),
        ("  --------------------------------------------------------------------", SYN_COMM, False),
        ("  Flash / Binary Size      111,616 bytes             [measured]", SYN_TEXT, False),
        ("  RAM (Application State)  3 bytes                   [statically calculated]", ACCENT_GREEN, True),
        ("    Note: State: 0 B, IO: 3 B, Shared: 0 B", SYN_COMM, False),
        ("  Stack Frame Depth        bounded (flat scan loop)  [statically calculated]", ACCENT_GREEN, True),
        ("    Note: Non-recursive, static dispatch with flat task call frames", SYN_COMM, False),
        ("  Execution Timing         sub-microsecond / scan    [estimated]", SYN_TEXT, False),
        ("======================================================================", SYN_COMM, False),
    ]

    for text, color, highlight in lines:
        if highlight and "RAM (Application State)" in text:
            # Highlight card for RAM
            d.rounded_rectangle([cx - 10, cy - 4, cx + 1020, cy + 30], radius=4, fill=(35, 60, 45), outline=ACCENT_GREEN, width=1)
        elif highlight and "Stack Frame Depth" in text:
            # Highlight card for Stack
            d.rounded_rectangle([cx - 10, cy - 4, cx + 1020, cy + 30], radius=4, fill=(35, 60, 45), outline=ACCENT_GREEN, width=1)

        d.text((cx, cy), text, fill=color, font=f_mono_b if highlight else f_mono)
        cy += 31

    # Right Side Callout Cards
    rx = 1200
    ry = 220
    d.rounded_rectangle([rx, ry, rx + 620, ry + 220], radius=14, fill=DARK_PANEL, outline=ACCENT_GREEN, width=2)
    d.text((rx + 30, ry + 25), "STATIC MEMORY GUARANTEE", fill=ACCENT_GREEN, font=f_callout)
    d.text((rx + 30, ry + 75), "RAM (Application State): 3 bytes", fill=TEXT_WHITE, font=f_mono_b)
    d.text((rx + 30, ry + 120), "Zero dynamic allocation (malloc/new). All state", fill=TEXT_MUTED, font=f_mono)
    d.text((rx + 30, ry + 155), "and IO buffers are statically known at compile time.", fill=TEXT_MUTED, font=f_mono)

    ry += 270
    d.rounded_rectangle([rx, ry, rx + 620, ry + 220], radius=14, fill=DARK_PANEL, outline=ACCENT_BLUE, width=2)
    d.text((rx + 30, ry + 25), "BOUNDED STACK DEPTH", fill=ACCENT_BLUE, font=f_callout)
    d.text((rx + 30, ry + 75), "Stack: bounded (flat scan loop)", fill=TEXT_WHITE, font=f_mono_b)
    d.text((rx + 30, ry + 120), "Zero recursion. Tasks compile to flat sequential", fill=TEXT_MUTED, font=f_mono)
    d.text((rx + 30, ry + 155), "statements. No surprise stack overflows at runtime.", fill=TEXT_MUTED, font=f_mono)

    for p in out_paths:
        safe_save(im, p)


# -------------------------------------------------------------
# 7. 0.14 pipeline.png (The SMFlow Compilation Pipeline)
# -------------------------------------------------------------
def make_pipeline(out_paths):
    im = Image.new("RGB", (1920, 1080), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 48)
    f_sub = get_font(REG_FONTS, 26)
    f_box_h = get_font(BOLD_FONTS, 28)
    f_box_desc = get_font(REG_FONTS, 20)
    f_err = get_font(BOLD_FONTS, 22)
    f_callout = get_font(BOLD_FONTS, 24)

    # Header
    d.text((120, 80), "THE COMPILATION PIPELINE", fill=TEXT_WHITE, font=f_title)
    d.text((120, 145), "Visual graphs compile ahead-of-time to native C++ and machine binaries. Zero runtime on controller.", fill=TEXT_MUTED, font=f_sub)

    # Main Pipeline Boxes in a Clean Horizontal Flow (left-to-right) with validation branch
    # Stages:
    # 1. Visual Graph (.smflow)
    # 2. Project Model
    # 3. Validation (Error branch down!)
    # 4. Typed IR
    # 5. Target Lowering
    # 6. Generated C++
    # 7. Native Binary
    
    stages = [
        ("1. Visual Graph", ".smflow JSON file\nNodes, ports, wires", ACCENT_ORANGE),
        ("2. Project Model", "In-memory AST\nTask & IO schema", TEXT_WHITE),
        ("3. Validation", "Type check, loops,\nrefusal rules", ACCENT_YELLOW),
        ("4. Typed IR", "Normalized SSA-like\nintermediate form", ACCENT_BLUE),
        ("5. Lowering", "Target hardware &\nperipherals map", ACCENT_PURPLE),
        ("6. Generated C++", "application.cpp\nmain.cpp, hardware.cpp", ACCENT_GREEN),
        ("7. Native Binary", "ELF / HEX / UF2\nExecuted directly", ACCENT_ORANGE),
    ]

    bx = 90
    bw = 215
    bh = 170
    gap = 42
    by = 380

    for i, (title, desc, color) in enumerate(stages):
        cur_x = bx + i * (bw + gap)
        # Box
        d.rounded_rectangle([cur_x, by, cur_x + bw, by + bh], radius=14, fill=DARK_PANEL, outline=color, width=2)
        # Top color accent
        d.rounded_rectangle([cur_x, by, cur_x + bw, by + 10], radius=4, fill=color)
        
        d.text((cur_x + 18, by + 26), title, fill=TEXT_WHITE, font=f_box_h)
        d.text((cur_x + 18, by + 75), desc, fill=TEXT_MUTED, font=f_box_desc)

        # Right arrow
        if i < len(stages) - 1:
            ax = cur_x + bw
            ay = by + bh // 2
            d.line([(ax + 6, ay), (ax + gap - 6, ay)], fill=TEXT_FAINT, width=3)
            d.polygon([(ax + gap, ay), (ax + gap - 12, ay - 7), (ax + gap - 12, ay + 7)], fill=TEXT_FAINT)

    # Validation Failure Branch (Down from Stage 3: Validation)
    val_x = bx + 2 * (bw + gap) + bw // 2
    d.line([(val_x, by + bh), (val_x, by + bh + 100)], fill=ACCENT_RED, width=3)
    d.polygon([(val_x, by + bh + 100), (val_x - 7, by + bh + 88), (val_x + 7, by + bh + 88)], fill=ACCENT_RED)

    # Failure Box
    fail_w, fail_h = 320, 110
    fail_x = val_x - fail_w // 2
    fail_y = by + bh + 100
    d.rounded_rectangle([fail_x, fail_y, fail_x + fail_w, fail_y + fail_h], radius=12, fill=DARK_PANEL, outline=ACCENT_RED, width=2)
    d.text((fail_x + 20, fail_y + 20), "Validation Failure", fill=ACCENT_RED, font=f_err)
    d.text((fail_x + 20, fail_y + 55), "Compilation aborted with diagnostic.\nOffending node highlighted.", fill=TEXT_MUTED, font=f_box_desc)

    # Bottom Delivery Banner
    d.rounded_rectangle([120, 850, 1800, 980], radius=16, fill=DARK_PANEL, outline=ACCENT_GREEN, width=2)
    d.text((160, 885), "THE DELIVERABLE IS REAL C++ SOURCE CODE", fill=ACCENT_GREEN, font=f_callout)
    d.text((160, 925), "No interpreter. No Python/Node/JVM runtime. No SMFlow libraries on the controller hardware.", fill=TEXT_WHITE, font=f_sub)

    for p in out_paths:
        safe_save(im, p)


# -------------------------------------------------------------
# 8. Video Card: Cold Open Title Card
# -------------------------------------------------------------
def make_title_card(out_path):
    im = Image.new("RGB", (1920, 1080), DARK_BG)
    d = ImageDraw.Draw(im)

    f_series = get_font(BOLD_FONTS, 32)
    f_title = get_font(BOLD_FONTS, 72)
    f_sub = get_font(REG_FONTS, 34)
    f_badge = get_font(MONO_BOLD, 22)

    # Brand badge
    d.rounded_rectangle([120, 360, 290, 410], radius=8, fill=ACCENT_ORANGE)
    d.text((140, 372), "SMFLOW", fill=TEXT_WHITE, font=f_badge)
    d.text((315, 372), "FUNDAMENTALS SERIES", fill=TEXT_MUTED, font=f_series)

    # Big Title
    d.text((120, 450), "Lab 0 — Concepts", fill=TEXT_WHITE, font=f_title)
    d.text((120, 560), "How SMFlow Works: Scans, Compilers, and Determinism", fill=ACCENT_BLUE, font=f_sub)

    # Bottom border line
    d.line([(120, 680), (1800, 680)], fill=DARK_BORDER, width=2)
    d.text((120, 720), "Target: 14–16 min  ·  Hardware: None  ·  The 20% that transfers directly", fill=TEXT_FAINT, font=f_sub)

    safe_save(im, out_path)


# -------------------------------------------------------------
# 9. Video Card: Translation Table (SMFlow vs PLC vs Arduino)
# -------------------------------------------------------------
def make_translation_table(out_path):
    im = Image.new("RGB", (1920, 1080), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 44)
    f_sub = get_font(REG_FONTS, 24)
    f_th = get_font(BOLD_FONTS, 26)
    f_cell_bold = get_font(BOLD_FONTS, 22)
    f_cell = get_font(REG_FONTS, 22)

    d.text((120, 70), "THE TRANSLATION TABLE", fill=TEXT_WHITE, font=f_title)
    d.text((120, 130), "Roughly 80% transfers directly. Here is how familiar concepts map to SMFlow.", fill=TEXT_MUTED, font=f_sub)

    rows = [
        ("Scan", "Scan cycle & I/O image", "One pass of loop() — on a fixed period"),
        ("Task", "Program / POU with cycle time", "A timed slice of loop() (hand-rolled millis())"),
        ("Init task", "First-scan bit (FirstScan / SM0.1)", "setup()"),
        ("Interrupt task", "Hardware interrupt OB", "attachInterrupt() ISR"),
        ("Node", "Instruction / function block", "An expression or statement"),
        ("Wire", "Rung connectivity / FBD link", "Passing a value between expressions"),
        ("Shared variable", "Global tag / M-memory", "A static or global variable"),
        ("Logical I/O", "Symbolic tag (%I0.0 <-> Start)", "#define PIN_START 14 (never written)"),
        ("Target", "CPU model in hardware catalog", "Board selected in Arduino IDE"),
    ]

    tx = 120
    ty = 190
    col_w1, col_w2, col_w3 = 360, 600, 720
    row_h = 70

    # Header Row
    d.rounded_rectangle([tx, ty, tx + col_w1 + col_w2 + col_w3, ty + 60], radius=10, fill=DARK_PANEL_2)
    d.text((tx + 25, ty + 16), "SMFlow Concept", fill=ACCENT_ORANGE, font=f_th)
    d.text((tx + col_w1 + 25, ty + 16), "PLC Equivalent", fill=ACCENT_BLUE, font=f_th)
    d.text((tx + col_w1 + col_w2 + 25, ty + 16), "Arduino / Embedded C Equivalent", fill=ACCENT_GREEN, font=f_th)
    ty += 70

    for i, (c1, c2, c3) in enumerate(rows):
        bg = DARK_PANEL if i % 2 == 0 else DARK_BG
        d.rounded_rectangle([tx, ty, tx + col_w1 + col_w2 + col_w3, ty + row_h - 10], radius=8, fill=bg, outline=DARK_BORDER, width=1)
        d.text((tx + 25, ty + 16), c1, fill=TEXT_WHITE, font=f_cell_bold)
        d.text((tx + col_w1 + 25, ty + 16), c2, fill=TEXT_MUTED, font=f_cell)
        d.text((tx + col_w1 + col_w2 + 25, ty + 16), c3, fill=TEXT_MUTED, font=f_cell)
        ty += row_h

    safe_save(im, out_path)


# -------------------------------------------------------------
# 10. Video Card: Section 7 The 3 Columns (GUARANTEED / MEASURED / NOT CLAIMED)
# -------------------------------------------------------------
def make_three_columns(out_path):
    im = Image.new("RGB", (1920, 1080), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 48)
    f_sub = get_font(REG_FONTS, 26)
    f_col_h = get_font(BOLD_FONTS, 36)
    f_col_sub = get_font(BOLD_FONTS, 26)
    f_body = get_font(REG_FONTS, 22)
    f_body_b = get_font(BOLD_FONTS, 22)

    # Header
    d.text((120, 80), "THE CONTRACT: DESIGN FOR ORDER, MEASURE THE TIME", fill=TEXT_WHITE, font=f_title)
    d.text((120, 145), "Never confuse execution order with execution time. Three explicit architectural tiers:", fill=TEXT_MUTED, font=f_sub)

    col_w = 510
    col_h = 660
    col_y = 230
    gap = 45
    start_x = 120

    columns = [
        (
            "GUARANTEED",
            "Deterministic Logical Execution",
            ACCENT_GREEN,
            [
                ("Compile-Time Order:", "Evaluation order is computed ahead of time. No race conditions."),
                ("Byte-Identical Builds:", "Same project built twice produces bit-for-bit identical C++."),
                ("Pure Scan Functions:", "Same inputs + same retained state -> exactly the same outputs every scan."),
                ("Bounded Stack Depth:", "Flat scan loop with zero recursion. No stack exhaustion."),
            ]
        ),
        (
            "MEASURED",
            "Execution Time & Counters",
            ACCENT_BLUE,
            [
                ("Observed on Hardware:", "Timing is measured on the physical target after the fact."),
                ("Scan Diagnostics:", "Every task tracks execution time, overruns, and deadline misses."),
                ("Budget Checks:", "Optional budget threshold emits diagnostic warnings when exceeded."),
                ("Zero in Simulation:", "Simulated scans take zero simulated time. Numbers only matter on copper."),
            ]
        ),
        (
            "NOT CLAIMED",
            "Hard Real-Time",
            ACCENT_RED,
            [
                ("No Deadline Guarantee:", "SMFlow will not promise a hard real-time deadline is met."),
                ("Cooperative Superloop:", "Single-threaded scheduler. A long task will delay a higher-priority one."),
                ("No Admission Control:", "Not an RTOS with preemption guarantees."),
                ("Know at Architecture:", "If you need provable microsecond response, SMFlow is not that tool."),
            ]
        ),
    ]

    for i, (title, subtitle, color, points) in enumerate(columns):
        cx = start_x + i * (col_w + gap)
        # Outer Card
        d.rounded_rectangle([cx, col_y, cx + col_w, col_y + col_h], radius=16, fill=DARK_PANEL, outline=color, width=3)
        # Top Header Bar
        d.rounded_rectangle([cx, col_y, cx + col_w, col_y + 110], radius=16, fill=DARK_PANEL_2)
        d.rounded_rectangle([cx, col_y, cx + col_w, col_y + 12], radius=4, fill=color)

        d.text((cx + 30, col_y + 24), title, fill=color, font=f_col_h)
        d.text((cx + 30, col_y + 68), subtitle, fill=TEXT_WHITE, font=f_col_sub)

        py = col_y + 150
        for p_title, p_desc in points:
            d.text((cx + 30, py), p_title, fill=color, font=f_body_b)
            py += 32
            d.text((cx + 30, py), p_desc, fill=TEXT_MUTED, font=f_body)
            py += 64

    # Bottom Quote
    d.text((120, 940), "“Design for the order, measure the time, and never confuse the two.”", fill=TEXT_WHITE, font=f_sub)

    safe_save(im, out_path)


# -------------------------------------------------------------
# 11. Code Hero Shot: application.cpp (2 lines logic)
# -------------------------------------------------------------
def make_code_application(out_path):
    im = Image.new("RGB", (1920, 1080), CODE_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 24)
    f_mono = get_font(MONO_FONTS, 28)
    f_mono_b = get_font(MONO_BOLD, 28)
    f_sub = get_font(REG_FONTS, 26)

    # Window
    m = 80
    d.rounded_rectangle([m, m, 1920 - m, 1080 - m], radius=16, fill=(30, 30, 30), outline=CODE_BORDER, width=2)
    # Tab bar
    d.rounded_rectangle([m, m, 1920 - m, m + 60], radius=16, fill=(37, 37, 38))
    d.circle((m + 30, m + 30), 7, fill=(239, 68, 68))
    d.circle((m + 55, m + 30), 7, fill=(245, 158, 11))
    d.circle((m + 80, m + 30), 7, fill=(34, 197, 94))
    
    # Active tab
    d.rounded_rectangle([m + 120, m + 10, m + 360, m + 60], radius=6, fill=CODE_BG)
    d.text((m + 145, m + 20), "application.cpp", fill=TEXT_WHITE, font=f_title)

    cx = m + 80
    cy = m + 110

    code = [
        ("// Generated by SMFlow. Do not edit — overwritten on next build.", SYN_COMM),
        ("", SYN_TEXT),
        ("#include \"application.h\"", SYN_STR),
        ("", SYN_TEXT),
        ("namespace smflow", SYN_KW),
        ("{", SYN_TEXT),
        ("", SYN_TEXT),
        ("void MainTask(IO& io)", SYN_FUNC),
        ("{", SYN_TEXT),
        ("    const bool startButton = io.StartButton;", SYN_TEXT),
        ("", SYN_TEXT),
        ("    io.Motor = !startButton;", SYN_TEXT),
        ("}", SYN_TEXT),
        ("", SYN_TEXT),
        ("}  // namespace smflow", SYN_COMM),
    ]

    for line, color in code:
        if "io.Motor = !startButton;" in line or "const bool startButton" in line:
            # Highlight box
            d.rounded_rectangle([cx - 15, cy - 4, cx + 1200, cy + 40], radius=6, fill=SYN_HL_BG)
            d.text((cx, cy), line, fill=ACCENT_YELLOW, font=f_mono_b)
        else:
            d.text((cx, cy), line, fill=color, font=f_mono)
        cy += 46

    # Bottom callout
    d.text((m + 80, 1080 - m - 60), "Hero shot: Plain, readable, standard C++. No runtime library. No magic.", fill=ACCENT_GREEN, font=f_sub)

    safe_save(im, out_path)


# -------------------------------------------------------------
# 12. Code Hero Shot: main.cpp Scan Loop (ReadInputs -> WriteOutputs)
# -------------------------------------------------------------
def make_code_main_scan(out_path):
    im = Image.new("RGB", (1920, 1080), CODE_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 24)
    f_mono = get_font(MONO_FONTS, 26)
    f_mono_b = get_font(MONO_BOLD, 26)
    f_callout = get_font(BOLD_FONTS, 28)

    # Window
    m = 80
    d.rounded_rectangle([m, m, 1920 - m, 1080 - m], radius=16, fill=(30, 30, 30), outline=CODE_BORDER, width=2)
    d.rounded_rectangle([m, m, 1920 - m, m + 60], radius=16, fill=(37, 37, 38))
    d.circle((m + 30, m + 30), 7, fill=(239, 68, 68))
    d.circle((m + 55, m + 30), 7, fill=(245, 158, 11))
    d.circle((m + 80, m + 30), 7, fill=(34, 197, 94))
    
    d.rounded_rectangle([m + 120, m + 10, m + 320, m + 60], radius=6, fill=CODE_BG)
    d.text((m + 145, m + 20), "main.cpp", fill=TEXT_WHITE, font=f_title)

    cx = m + 80
    cy = m + 110

    code = [
        ("for (;;)", SYN_KW, False),
        ("{", SYN_TEXT, False),
        ("    // One input snapshot per tick, shared by every task.", SYN_COMM, False),
        ("    smflow::ReadInputs(io);     // <-- SNAPSHOT INPUTS", ACCENT_BLUE, True),
        ("", SYN_TEXT, False),
        ("    if (elapsedMs % 10u == 0)", SYN_KW, False),
        ("    {", SYN_TEXT, False),
        ("        const std::uint64_t started = smflow::Now();", SYN_TEXT, False),
        ("        smflow::MainTask(io);    // <-- RUN LOGIC", ACCENT_ORANGE, True),
        ("        Account(diagnostics[0], started);", SYN_TEXT, False),
        ("    }", SYN_TEXT, False),
        ("", SYN_TEXT, False),
        ("    smflow::WriteOutputs(io);   // <-- COMMIT OUTPUTS", ACCENT_GREEN, True),
        ("", SYN_TEXT, False),
        ("    elapsedMs += kTickMs;", SYN_TEXT, False),
        ("    std::this_thread::sleep_for(std::chrono::milliseconds(kTickMs));", SYN_TEXT, False),
        ("}", SYN_TEXT, False),
    ]

    for line, color, hl in code:
        if hl:
            d.rounded_rectangle([cx - 15, cy - 4, cx + 1300, cy + 38], radius=6, fill=SYN_HL_BG)
            d.text((cx, cy), line, fill=color, font=f_mono_b)
        else:
            d.text((cx, cy), line, fill=color, font=f_mono)
        cy += 44

    d.text((m + 80, 1080 - m - 60), "Same inputs + same state -> same outputs. Always.", fill=ACCENT_ORANGE, font=f_callout)

    safe_save(im, out_path)


# -------------------------------------------------------------
# 13. Code Hero Shot: LoadShared with Critical Section
# -------------------------------------------------------------
def make_code_load_shared(out_path):
    im = Image.new("RGB", (1920, 1080), CODE_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 24)
    f_mono = get_font(MONO_FONTS, 26)
    f_mono_b = get_font(MONO_BOLD, 26)
    f_callout = get_font(BOLD_FONTS, 28)

    m = 80
    d.rounded_rectangle([m, m, 1920 - m, 1080 - m], radius=16, fill=(30, 30, 30), outline=CODE_BORDER, width=2)
    d.rounded_rectangle([m, m, 1920 - m, m + 60], radius=16, fill=(37, 37, 38))
    d.circle((m + 30, m + 30), 7, fill=(239, 68, 68))
    d.circle((m + 55, m + 30), 7, fill=(245, 158, 11))
    d.circle((m + 80, m + 30), 7, fill=(34, 197, 94))
    
    d.rounded_rectangle([m + 120, m + 10, m + 360, m + 60], radius=6, fill=CODE_BG)
    d.text((m + 145, m + 20), "application.cpp", fill=TEXT_WHITE, font=f_title)

    cx = m + 80
    cy = m + 120

    code = [
        ("// Atomic Shared Variable Accessors (Cross-Task State)", SYN_COMM, False),
        ("", SYN_TEXT, False),
        ("bool LoadShared_Enable()", SYN_FUNC, False),
        ("{", SYN_TEXT, False),
        ("    EnterCritical();        // <-- Interrupts masked / atomic guard", ACCENT_YELLOW, True),
        ("    const bool value = g_shared.Enable;", SYN_TEXT, False),
        ("    ExitCritical();         // <-- Guard released", ACCENT_YELLOW, True),
        ("", SYN_TEXT, False),
        ("    return value;", SYN_KW, False),
        ("}", SYN_TEXT, False),
        ("", SYN_TEXT, False),
        ("void StoreShared_Enable(bool value)", SYN_FUNC, False),
        ("{", SYN_TEXT, False),
        ("    EnterCritical();", ACCENT_YELLOW, True),
        ("    g_shared.Enable = value;", SYN_TEXT, False),
        ("    ExitCritical();", ACCENT_YELLOW, True),
        ("}", SYN_TEXT, False),
    ]

    for line, color, hl in code:
        if hl:
            d.rounded_rectangle([cx - 15, cy - 4, cx + 1300, cy + 38], radius=6, fill=SYN_HL_BG)
            d.text((cx, cy), line, fill=color, font=f_mono_b)
        else:
            d.text((cx, cy), line, fill=color, font=f_mono)
        cy += 44

    d.text((m + 80, 1080 - m - 60), "Arduino: this is volatile + noInterrupts(), generated automatically for you.", fill=ACCENT_GREEN, font=f_callout)

    safe_save(im, out_path)


# -------------------------------------------------------------
# 15. Callout Cards for Video Narration
# -------------------------------------------------------------
def make_callout_card(out_path, title, main_text, sub_text, accent_color):
    im = Image.new("RGB", (1920, 1080), DARK_BG)
    d = ImageDraw.Draw(im)

    f_badge = get_font(MONO_BOLD, 24)
    f_title = get_font(BOLD_FONTS, 64)
    f_sub = get_font(REG_FONTS, 32)

    cx, cy = 960, 540
    cw, ch = 1500, 480
    x0, y0 = cx - cw // 2, cy - ch // 2

    d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=20, fill=DARK_PANEL, outline=accent_color, width=3)
    d.rounded_rectangle([x0, y0, x0 + cw, y0 + 16], radius=6, fill=accent_color)

    # Badge
    bbox = f_badge.getbbox(title)
    bw = (bbox[2] - bbox[0]) + 30
    d.rounded_rectangle([x0 + 60, y0 + 60, x0 + 60 + bw, y0 + 105], radius=8, fill=DARK_PANEL_2, outline=accent_color, width=1)
    d.text((x0 + 75, y0 + 68), title, fill=accent_color, font=f_badge)

    # Main Big Text
    d.text((x0 + 60, y0 + 150), main_text, fill=TEXT_WHITE, font=f_title)
    d.text((x0 + 60, y0 + 280), sub_text, fill=TEXT_MUTED, font=f_sub)

    safe_save(im, out_path)

def make_short_snapshot(out_path):
    im = Image.new("RGB", (1080, 1920), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 56)
    f_sub = get_font(REG_FONTS, 32)
    f_card_h = get_font(BOLD_FONTS, 38)
    f_mono = get_font(MONO_BOLD, 28)
    f_body = get_font(REG_FONTS, 28)

    d.text((80, 140), "THE ONE THING", fill=TEXT_WHITE, font=f_title)
    d.text((80, 210), "ARDUINO DEVS GET WRONG", fill=ACCENT_ORANGE, font=f_title)
    d.text((80, 290), "I/O is snapshotted, not polled live.", fill=TEXT_MUTED, font=f_sub)

    # Big Card 1: What embedded C thinks
    d.rounded_rectangle([80, 400, 1000, 780], radius=18, fill=DARK_PANEL, outline=DARK_BORDER, width=2)
    d.text((120, 440), "Embedded C / Arduino Instinct:", fill=ACCENT_BLUE, font=f_card_h)
    d.text((120, 510), "int state = digitalRead(PIN);", fill=TEXT_WHITE, font=f_mono)
    d.text((120, 580), "You expect to poll copper pins mid-loop", fill=TEXT_MUTED, font=f_body)
    d.text((120, 625), "and react in microseconds.", fill=TEXT_MUTED, font=f_body)

    # Big Card 2: What SMFlow actually does
    d.rounded_rectangle([80, 840, 1000, 1450], radius=18, fill=DARK_PANEL, outline=ACCENT_GREEN, width=3)
    d.rounded_rectangle([80, 840, 1000, 856], radius=6, fill=ACCENT_GREEN)
    d.text((120, 890), "SMFlow Architecture:", fill=ACCENT_GREEN, font=f_card_h)
    d.text((120, 960), "1. Snapshot inputs at boundary", fill=TEXT_WHITE, font=f_mono)
    d.text((120, 1030), "2. Pin changes 2ms in? IGNORED", fill=ACCENT_RED, font=f_mono)
    d.text((120, 1100), "3. Next scan boundary? REACTS", fill=ACCENT_GREEN, font=f_mono)
    d.text((120, 1190), "Why? It makes every scan a PURE FUNCTION.", fill=TEXT_WHITE, font=f_body)
    d.text((120, 1245), "Same inputs + state -> Same outputs. Always.", fill=ACCENT_ORANGE, font=f_mono)
    d.text((120, 1310), "Deterministic, testable, verifiable.", fill=TEXT_MUTED, font=f_body)

    d.text((80, 1720), "Lab 0 — Concepts", fill=TEXT_WHITE, font=f_title)
    d.text((80, 1790), "SMFlow Fundamentals", fill=ACCENT_ORANGE, font=f_sub)

    safe_save(im, out_path)

def make_short_tick_rate(out_path):
    im = Image.new("RGB", (1080, 1920), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 56)
    f_sub = get_font(REG_FONTS, 32)
    f_card_h = get_font(BOLD_FONTS, 42)
    f_mono = get_font(MONO_BOLD, 36)
    f_body = get_font(REG_FONTS, 28)

    d.text((80, 140), "WHAT TICK RATE?", fill=TEXT_WHITE, font=f_title)
    d.text((80, 210), "THE GCD SCHEDULER", fill=ACCENT_ORANGE, font=f_title)
    d.text((80, 290), "Two tasks: 10 ms and 25 ms.", fill=TEXT_MUTED, font=f_sub)

    # Question card
    d.rounded_rectangle([80, 420, 1000, 750], radius=18, fill=DARK_PANEL, outline=DARK_BORDER, width=2)
    d.text((120, 470), "The Setup:", fill=TEXT_WHITE, font=f_card_h)
    d.text((120, 550), "Task A: 10 ms period", fill=ACCENT_BLUE, font=f_mono)
    d.text((120, 620), "Task B: 25 ms period", fill=ACCENT_ORANGE, font=f_mono)
    d.text((120, 690), "What rate does the scheduler run at?", fill=TEXT_MUTED, font=f_body)

    # Answer card
    d.rounded_rectangle([80, 820, 1000, 1450], radius=18, fill=DARK_PANEL, outline=ACCENT_GREEN, width=3)
    d.rounded_rectangle([80, 820, 1000, 836], radius=6, fill=ACCENT_GREEN)
    d.text((120, 880), "The Answer: 5 ms", fill=ACCENT_GREEN, font=f_card_h)
    d.text((120, 960), "GCD(10, 25) = 5 ms", fill=ACCENT_YELLOW, font=f_mono)
    d.text((120, 1050), "In the generated C++:", fill=TEXT_WHITE, font=f_body)
    d.text((120, 1120), "kTickMs = 5;", fill=ACCENT_YELLOW, font=f_mono)
    d.text((120, 1190), "elapsedMs % 10 == 0 -> Task A", fill=ACCENT_BLUE, font=f_body)
    d.text((120, 1245), "elapsedMs % 25 == 0 -> Task B", fill=ACCENT_ORANGE, font=f_body)
    d.text((120, 1330), "Zero drift. Zero rounding error. Exact periods.", fill=TEXT_WHITE, font=f_body)

    d.text((80, 1720), "Lab 0 — Concepts", fill=TEXT_WHITE, font=f_title)
    d.text((80, 1790), "SMFlow Fundamentals", fill=ACCENT_ORANGE, font=f_sub)

    safe_save(im, out_path)

def make_shorts_three_columns(out_path):
    im = Image.new("RGB", (1080, 1920), DARK_BG)
    d = ImageDraw.Draw(im)

    f_title = get_font(BOLD_FONTS, 52)
    f_sub = get_font(REG_FONTS, 32)
    f_col_h = get_font(BOLD_FONTS, 42)
    f_body = get_font(REG_FONTS, 28)
    f_body_b = get_font(BOLD_FONTS, 30)

    d.text((80, 120), "THE SLIDE NOBODY PUTS", fill=TEXT_WHITE, font=f_title)
    d.text((80, 185), "IN A SALES DECK", fill=ACCENT_ORANGE, font=f_title)
    d.text((80, 260), "SMFlow's three explicit architectural tiers:", fill=TEXT_MUTED, font=f_sub)

    cards = [
        ("GUARANTEED", "Deterministic Logical Execution", ACCENT_GREEN, "Same inputs + same state -> same outputs every time. Byte-identical builds. Bounded stack depth."),
        ("MEASURED", "Execution Time & Counters", ACCENT_BLUE, "Observed on hardware after the fact. Overruns, scan duration, and deadline misses tracked per task."),
        ("NOT CLAIMED", "Hard Real-Time", ACCENT_RED, "No promised deadline. Cooperative superloop, not an RTOS with admission control. Know before you commission."),
    ]

    card_y = 350
    card_h = 390
    card_w = 920

    for title, subtitle, color, body in cards:
        cx = 80
        d.rounded_rectangle([cx, card_y, cx + card_w, card_y + card_h], radius=20, fill=DARK_PANEL, outline=color, width=3)
        d.rounded_rectangle([cx, card_y, cx + card_w, card_y + 110], radius=20, fill=DARK_PANEL_2)
        d.rounded_rectangle([cx, card_y, cx + card_w, card_y + 14], radius=6, fill=color)

        d.text((cx + 35, card_y + 24), title, fill=color, font=f_col_h)
        d.text((cx + 35, card_y + 70), subtitle, fill=TEXT_WHITE, font=f_body_b)

        # Body text wrapped
        words = body.split()
        lines, cur = [], ""
        for w in words:
            test = f"{cur} {w}".strip()
            if f_body.getbbox(test)[2] < card_w - 70:
                cur = test
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)

        by = card_y + 140
        for l in lines:
            d.text((cx + 35, by), l, fill=TEXT_MUTED, font=f_body)
            by += 44

        card_y += card_h + 50

    d.text((80, 1720), "Design for the order.", fill=TEXT_WHITE, font=f_title)
    d.text((80, 1790), "Measure the time.", fill=ACCENT_ORANGE, font=f_title)

    safe_save(im, out_path)


def main():
    print("Generating Lab 0 1920x1080 images and production assets...")

    # 1. Backfill the 7 Diagram / Terminal / Report shots in training/lab-00-concepts/images/
    # And mirror them into training/production/lab-00-assets/
    make_scan_diagram([LAB0_IMAGES / "scan-diagram.png", PROD_ASSETS / "0.02-scan-diagram.png"])
    make_snapshot_timing([LAB0_IMAGES / "snapshot-timing.png", PROD_ASSETS / "0.03-snapshot-timing.png"])
    make_tick_gcd([LAB0_IMAGES / "tick-gcd.png", PROD_ASSETS / "0.05-tick-gcd.png"])
    make_io_binding([LAB0_IMAGES / "io-binding.png", PROD_ASSETS / "0.09-io-binding.png"])
    make_targets_cli([LAB0_IMAGES / "targets-cli.png", PROD_ASSETS / "0.10-targets-cli.png"])
    make_build_report([LAB0_IMAGES / "build-report.png", PROD_ASSETS / "0.12-build-report.png"])
    make_pipeline([LAB0_IMAGES / "pipeline.png", PROD_ASSETS / "0.14-pipeline.png"])

    # 2. Video Production Specific Presentation Slides & Code Shots (1920x1080)
    make_title_card(PROD_ASSETS / "video-01-title-cold-open.png")
    make_translation_table(PROD_ASSETS / "video-02-translation-table.png")
    make_three_columns(PROD_ASSETS / "video-07-three-columns-contract.png")
    make_code_application(PROD_ASSETS / "video-code-01-application-cpp.png")
    make_code_main_scan(PROD_ASSETS / "video-code-02-main-scan-loop.png")
    make_code_load_shared(PROD_ASSETS / "video-code-03-load-shared-critical.png")

    # 3. Callout Cards from the Script
    make_callout_card(
        PROD_ASSETS / "video-callout-01-no-runtime.png",
        "ARCHITECTURAL PRINCIPLE",
        "No Interpreter · No Runtime",
        "No .NET, Node.js, Python, or JVM on the controller.\nThe controller never finds out a graph existed.",
        ACCENT_ORANGE
    )
    make_callout_card(
        PROD_ASSETS / "video-callout-02-pure-function.png",
        "MATHEMATICAL DETERMINISM",
        "Same Inputs + Same State\n→ Same Outputs. Always.",
        "Scan is a pure function. Eliminates mid-scan race conditions.",
        ACCENT_GREEN
    )
    make_callout_card(
        PROD_ASSETS / "video-callout-03-explicit-conversion.png",
        "TYPE SYSTEM INTEGRITY",
        "No Implicit Conversions",
        "Float cannot wire into int. Conversion is an explicit node placed on canvas.",
        ACCENT_BLUE
    )
    make_callout_card(
        PROD_ASSETS / "video-callout-04-next-lab.png",
        "UP NEXT",
        "Lab 1 — Your First Flow",
        "We build the smallest program that can exist,\nthen open up every line of the generated C++.",
        ACCENT_YELLOW
    )

    # 4. Shorts Vertical Assets (1080x1920)
    make_short_snapshot(PROD_ASSETS / "short-01-snapshot-claim.png")
    make_short_tick_rate(PROD_ASSETS / "short-02-tick-rate.png")
    make_shorts_three_columns(PROD_ASSETS / "short-03-three-columns.png")

    print("All assets successfully generated!")

if __name__ == "__main__":
    main()
