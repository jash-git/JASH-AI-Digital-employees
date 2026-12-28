---
name: circuit-diagram
description: "Use when drawing circuit diagrams: schemdraw + visual QA."
version: 1.0.0
author: Hermes Agent
license: MIT
dependencies: []
platforms: [linux]
metadata:
  hermes:
    tags: [circuit, schematic, electronics, schemdraw, diagram]
    related_skills: [architecture-diagram, excalidraw]
---

# 電路圖 / Circuit Diagram

Class: 畫電路圖、電子原理圖、電路示意圖 (schematic). NOT PCB 佈局/layout — if asked for board layout, say so plainly and suggest KiCad/Eagle instead.

## When to Use

- User asks to draw 電路圖/原理圖/電子電路/電路示意圖, or asks whether circuit diagrams can be drawn (capability question → demo one small circuit, then ask for the target circuit).
- Not for: PCB board layout (KiCad/Eagle), breadboard wiring photos, waveform/animation plots (manim-video / p5js), software architecture (architecture-diagram).

## Procedure
1. Convert the user's description into an explicit topology (components, values, series/parallel, polarity) before writing code.
2. Run the schemdraw script with `/home/vblinux/.venv/bin/python3` — schemdraw is installed in that venv; the default `python3` on PATH is a different venv without pip, so `pip install` there silently targets the wrong interpreter.
3. Save SVG (`d.save('x.svg')`), then `convert -density 150 x.svg x.png` (ImageMagick is available; no cairosvg/rsvg).
4. MANDATORY QA: `vision_analyze` the PNG — check loop closure (no open wire segments), source polarity, labels, diode/LED direction. schemdraw renders open circuits silently; code inspection alone missed a broken bottom wire that only the visual check caught.
5. Deliver absolute paths (SVG for vector, PNG for preview). Reply in 繁體中文.

## Rules (pitfalls)
- Close loops with computed lengths, never bare defaults: record the last element's endpoint (`led.end`) then `elm.Line().down(length=led.end.y)` and `elm.Line().left(length=led.end.x)` to land exactly on the source anchor. Default `Line()` lengths undershoot and leave the loop open without any error.
- Element classes are CamelCase: `elm.LED` (not `Led`), `elm.SourceV`, `elm.Resistor`. Discover exact names with `python3 -c "import schemdraw.elements as e; print([n for n in dir(e) if not n.startswith('_')])"`.
- `d += elem` is a statement, not an expression — assign first (`el = elm.X(); d += el`) when you need `.end`/`.anchor` afterwards.
- `SourceV().up()`: anchor (−) at the start point, end (+) at the top; route the loop + → loads → −.
- Complex boards: split into labeled blocks instead of one crowded sheet.

Depth: `references/recipes.md` — verified worked example, loop-closure pattern, element cheat sheet.
