#!/usr/bin/env python3
"""Build a 16:9 widescreen PowerPoint deck for Lab 0 (Concepts) video production.
Creates training/production/lab-00-presentation.pptx formatted for 1920x1080 presentation.
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent.parent.parent
OUTPUT_PPTX = ROOT / "training" / "production" / "lab-00-presentation.pptx"

# Dark Theme Colors
C_BG = RGBColor(24, 24, 27)         # #18181b
C_PANEL = RGBColor(39, 39, 42)      # #27272a
C_PANEL_2 = RGBColor(49, 49, 54)
C_BORDER = RGBColor(63, 63, 70)     # #3f3f46
C_TEXT_WHITE = RGBColor(244, 244, 245)
C_TEXT_MUTED = RGBColor(161, 161, 170)
C_TEXT_FAINT = RGBColor(113, 113, 122)

C_ORANGE = RGBColor(234, 88, 12)    # Brand
C_BLUE = RGBColor(56, 189, 248)
C_GREEN = RGBColor(34, 197, 94)
C_YELLOW = RGBColor(250, 204, 21)
C_RED = RGBColor(239, 68, 68)
C_PURPLE = RGBColor(192, 132, 252)

def set_slide_bg(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = C_BG

def add_header(slide, title, subtitle):
    tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(1.2))
    tf = tx_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p = tf.paragraphs[0]
    p.text = title
    p.font.name = "Segoe UI"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_WHITE

    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.name = "Segoe UI"
        p2.font.size = Pt(16)
        p2.font.color.rgb = C_TEXT_MUTED
        p2.space_before = Pt(6)

def build_deck():
    prs = Presentation()
    # 16:9 Widescreen: 13.333 x 7.5 inches
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # -------------------------------------------------------------
    # SLIDE 1: Title / Cold Open
    # -------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1)

    # Accent badge
    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.2), Inches(1.4), Inches(0.4))
    badge.fill.solid()
    badge.fill.fore_color.rgb = C_ORANGE
    badge.line.fill.background()
    p = badge.text_frame.paragraphs[0]
    p.text = "SMFLOW"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_WHITE
    p.alignment = PP_ALIGN.CENTER

    tb = s1.shapes.add_textbox(Inches(2.4), Inches(2.2), Inches(8), Inches(0.4))
    p = tb.text_frame.paragraphs[0]
    p.text = "FUNDAMENTALS SERIES"
    p.font.name = "Segoe UI"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_MUTED

    # Main Title
    tb_title = s1.shapes.add_textbox(Inches(0.8), Inches(2.8), Inches(11.7), Inches(2.5))
    tf = tb_title.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Lab 0 — Concepts"
    p.font.name = "Segoe UI"
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_WHITE

    p2 = tf.add_paragraph()
    p2.text = "How SMFlow Works: Scans, Compilers, and Determinism"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(24)
    p2.font.color.rgb = C_BLUE
    p2.space_before = Pt(12)

    p3 = tf.add_paragraph()
    p3.text = "Target: 14–16 min  ·  Hardware: None  ·  The 20% that transfers directly"
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(16)
    p3.font.color.rgb = C_TEXT_FAINT
    p3.space_before = Pt(36)

    # -------------------------------------------------------------
    # SLIDE 2: Translation Table
    # -------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s2)
    add_header(s2, "THE TRANSLATION TABLE", "Roughly 80% transfers directly. The vocabulary mappings you need to know.")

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

    t_top = Inches(1.8)
    t_left = Inches(0.8)
    t_w = Inches(11.7)
    row_h = Inches(0.52)

    # Header row
    hdr = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, t_left, t_top, t_w, Inches(0.45))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = C_PANEL_2
    hdr.line.fill.background()
    tf = hdr.text_frame
    p = tf.paragraphs[0]
    p.text = "SMFlow Concept                                   PLC Equivalent                                        Arduino / Embedded C"
    p.font.name = "Segoe UI"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_ORANGE

    for i, (c1, c2, c3) in enumerate(rows):
        cur_y = t_top + Inches(0.52) + i * row_h
        bg_card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, t_left, cur_y, t_w, row_h - Inches(0.06))
        bg_card.fill.solid()
        bg_card.fill.fore_color.rgb = C_PANEL if i % 2 == 0 else C_BG
        bg_card.line.color.rgb = C_BORDER
        bg_card.line.width = Pt(1)

        tf = bg_card.text_frame
        tf.word_wrap = False
        tf.margin_left = Inches(0.2)
        p = tf.paragraphs[0]
        p.text = f"{c1.ljust(22)} {c2.ljust(35)} {c3}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(13)
        p.font.color.rgb = C_TEXT_WHITE if i % 2 == 0 else C_TEXT_MUTED

    # -------------------------------------------------------------
    # SLIDE 3: The Compiler Pipeline
    # -------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s3)
    add_header(s3, "1. SMFLOW IS A COMPILER", "The visual graph is compiled source code. Not an interpreter. Not a scripting engine.")

    stages = [
        ("Visual Graph", ".smflow JSON\nNodes & wires", C_ORANGE),
        ("Project Model", "In-memory AST\nTask schema", C_TEXT_MUTED),
        ("Validation", "Type checks &\nrefusal rules", C_YELLOW),
        ("Typed IR", "Normalized SSA\nintermediate form", C_BLUE),
        ("Lowering", "Hardware profile\n& pins map", C_PURPLE),
        ("Generated C++", "application.cpp\nmain.cpp, hw.cpp", C_GREEN),
        ("Native Binary", "Executable / ELF\nZero runtime", C_ORANGE),
    ]

    bx = Inches(0.8)
    bw = Inches(1.4)
    bh = Inches(2.2)
    bgap = Inches(0.3)
    by = Inches(2.4)

    for i, (title, desc, col) in enumerate(stages):
        cur_x = bx + i * (bw + bgap)
        box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cur_x, by, bw, bh)
        box.fill.solid()
        box.fill.fore_color.rgb = C_PANEL
        box.line.color.rgb = col
        box.line.width = Pt(2)

        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.12)
        tf.margin_top = Inches(0.15)
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Segoe UI"
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = C_TEXT_WHITE

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.name = "Segoe UI"
        p2.font.size = Pt(11)
        p2.font.color.rgb = C_TEXT_MUTED
        p2.space_before = Pt(8)

        # Arrow
        if i < len(stages) - 1:
            ax = cur_x + bw + Inches(0.08)
            ay = by + bh / 2 - Inches(0.15)
            arr = s3.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, ax, ay, Inches(0.16), Inches(0.3))
            arr.fill.solid()
            arr.fill.fore_color.rgb = C_TEXT_FAINT
            arr.line.fill.background()

    # Bottom Callout Card
    callout = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.2), Inches(11.7), Inches(1.5))
    callout.fill.solid()
    callout.fill.fore_color.rgb = C_PANEL
    callout.line.color.rgb = C_ORANGE
    callout.line.width = Pt(2)
    tf = callout.text_frame
    tf.margin_left = Inches(0.4)
    tf.margin_top = Inches(0.2)
    p = tf.paragraphs[0]
    p.text = "NO RUNTIME ON THE CONTROLLER"
    p.font.name = "Segoe UI"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = C_ORANGE

    p2 = tf.add_paragraph()
    p2.text = "No interpreter. No Python, Node, JVM, or .NET. The controller never learns that a graph existed.\nThe generated C++ is standard code that compiles with gcc, clang, or arduino-cli."
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(14)
    p2.font.color.rgb = C_TEXT_WHITE
    p2.space_before = Pt(6)

    # -------------------------------------------------------------
    # SLIDE 4: The Scan Cycle
    # -------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s4)
    add_header(s4, "2. THE SCAN CYCLE", "Inputs snapshot → Run due tasks → Commit outputs → Diagnostics → Wait.")

    scan_phases = [
        ("1. Snapshot Inputs", "Read physical copper inputs once into memory (IO struct).\nMid-scan pin changes are ignored until next scan boundary.", C_BLUE, Inches(1.8)),
        ("2. Run Due Tasks", "Evaluate tasks due this tick in priority order to completion.\nSingle-threaded, cooperative scheduling. Zero preemption.", C_ORANGE, Inches(3.1)),
        ("3. Commit Outputs", "Push output struct to physical copper pins simultaneously.\nOnly the last written value ever reaches hardware.", C_GREEN, Inches(4.4)),
        ("4. Diagnostics", "Measure duration, record budget overruns and deadline misses.", C_PURPLE, Inches(5.7)),
    ]

    for title, desc, col, py in scan_phases:
        card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), py, Inches(8.5), Inches(1.1))
        card.fill.solid()
        card.fill.fore_color.rgb = C_PANEL
        card.line.color.rgb = col
        card.line.width = Pt(2)

        tf = card.text_frame
        tf.margin_left = Inches(0.3)
        tf.margin_top = Inches(0.15)
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Segoe UI"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = C_TEXT_WHITE

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.name = "Segoe UI"
        p2.font.size = Pt(12)
        p2.font.color.rgb = C_TEXT_MUTED
        p2.space_before = Pt(4)

    # Return loop
    loop_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.3), Inches(3.4), Inches(2.2), Inches(1.3))
    loop_box.fill.solid()
    loop_box.fill.fore_color.rgb = C_PANEL_2
    loop_box.line.color.rgb = C_ORANGE
    loop_box.line.width = Pt(2)
    tf = loop_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Wait for next tick"
    p.font.name = "Segoe UI"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_WHITE
    p.alignment = PP_ALIGN.CENTER
    p2 = tf.add_paragraph()
    p2.text = "(Sleep until deadline)"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(12)
    p2.font.color.rgb = C_TEXT_MUTED
    p2.alignment = PP_ALIGN.CENTER

    # -------------------------------------------------------------
    # SLIDE 5: The Three Tasks
    # -------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s5)
    add_header(s5, "3. TASKS", "Every node lives in exactly one task. There is no loose logic.")

    task_cards = [
        ("Normal Task", "Periodic Execution", C_BLUE, [
            "Repeats forever on an explicit period.",
            "Examples: 10 ms, 50 ms, 100 ms.",
            "Contains 95% of your application logic.",
            "Cooperative, single-threaded execution."
        ], Inches(0.8)),
        ("Init Task", "Runs Once on Boot", C_GREEN, [
            "Runs exactly once before the first scan tick.",
            "Replaces FirstScan bit / setup().",
            "Seeds state, initial variables, safe latches.",
            "Puts peripherals in initial modes."
        ], Inches(4.8)),
        ("Interrupt Task", "Hardware Edge Triggered", C_ORANGE, [
            "Compiles to real MCU ISR (outside scan).",
            "Catches microsecond pulses too short for period.",
            "Strictly restricted node types (no blocking I2C).",
            "Sharp tool: measure before using."
        ], Inches(8.8)),
    ]

    for title, sub, col, bullets, px in task_cards:
        card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, px, Inches(1.8), Inches(3.7), Inches(5.0))
        card.fill.solid()
        card.fill.fore_color.rgb = C_PANEL
        card.line.color.rgb = col
        card.line.width = Pt(2)

        tf = card.text_frame
        tf.margin_left = tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.25)
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Segoe UI"
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = col

        p2 = tf.add_paragraph()
        p2.text = sub
        p2.font.name = "Segoe UI"
        p2.font.size = Pt(14)
        p2.font.color.rgb = C_TEXT_WHITE
        p2.space_before = Pt(4)

        for b in bullets:
            pb = tf.add_paragraph()
            pb.text = f"• {b}"
            pb.font.name = "Segoe UI"
            pb.font.size = Pt(13)
            pb.font.color.rgb = C_TEXT_MUTED
            pb.space_before = Pt(14)

    # -------------------------------------------------------------
    # SLIDE 6: Guaranteed, Measured, Not Claimed (The Contract)
    # -------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s6)
    add_header(s6, "7. GUARANTEED, MEASURED, NOT CLAIMED", "Design for the order, measure the time, and never confuse the two.")

    contract_cols = [
        ("GUARANTEED", "Deterministic Logical Execution", C_GREEN, [
            "Order is computed at compile time.",
            "Byte-identical C++ builds from same source.",
            "Pure scan function: same inputs + state -> same outputs.",
            "Bounded stack depth: flat non-recursive loop."
        ], Inches(0.8)),
        ("MEASURED", "Execution Time & Counters", C_BLUE, [
            "Observations taken on hardware after the fact.",
            "Every task records scan duration & deadline misses.",
            "Budget overruns tracked and counted.",
            "Simulated time takes 0 ms (numbers only matter on target)."
        ], Inches(4.8)),
        ("NOT CLAIMED", "Hard Real-Time", C_RED, [
            "SMFlow does not promise a deadline is met.",
            "Cooperative superloop, not RTOS with preemption.",
            "Long scan in low-priority task delays higher ones.",
            "Know this now, not during commissioning."
        ], Inches(8.8)),
    ]

    for title, sub, col, bullets, px in contract_cols:
        card = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, px, Inches(1.8), Inches(3.7), Inches(5.0))
        card.fill.solid()
        card.fill.fore_color.rgb = C_PANEL
        card.line.color.rgb = col
        card.line.width = Pt(3)

        tf = card.text_frame
        tf.margin_left = tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.25)
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Segoe UI"
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = col

        p2 = tf.add_paragraph()
        p2.text = sub
        p2.font.name = "Segoe UI"
        p2.font.size = Pt(14)
        p2.font.bold = True
        p2.font.color.rgb = C_TEXT_WHITE
        p2.space_before = Pt(4)

        for b in bullets:
            pb = tf.add_paragraph()
            pb.text = f"• {b}"
            pb.font.name = "Segoe UI"
            pb.font.size = Pt(13)
            pb.font.color.rgb = C_TEXT_MUTED
            pb.space_before = Pt(14)

    prs.save(OUTPUT_PPTX)
    print(f"Presentation saved successfully to: {OUTPUT_PPTX}")

if __name__ == "__main__":
    build_deck()
