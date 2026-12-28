# schemdraw recipes

## Verified: closed LED loop (9V → 330Ω → LED)

```python
import schemdraw
import schemdraw.elements as elm

d = schemdraw.Drawing(show=False)
src = elm.SourceV().up().label('9V'); d += src
r   = elm.Resistor().right().label('330Ω'); d += r
led = elm.LED().right().label('LED'); d += led
# close the loop with computed lengths: down to y=0, left to x=0 (source anchor)
d += elm.Line().down(length=led.end.y)
d += elm.Line().left(length=led.end.x)
d.save('circuit_demo.svg')
```

Render + QA:

```
convert -density 150 circuit_demo.svg circuit_demo.png
```

Then `vision_analyze` the PNG. Expected result: closed rectangle, source + on top, LED anode on the left (forward-biased), ~21mA for a red LED at (9V−2V)/330Ω.

## Loop-closure pattern (applies to every schematic)

For any rectangular loop, record the last component's `.end`, then:

```python
d += elm.Line().down(length=end.y)
d += elm.Line().left(length=end.x)
```

Never rely on bare `elm.Line()` defaults — they undershoot, and schemdraw draws the resulting open circuit without warning. The vision-QA step exists precisely to catch this.

## Common elements (CamelCase names)

- Sources: `SourceV` (voltage), `SourceI` (current) — with `.up()`, + is at the element end.
- Passives: `Resistor`, `Capacitor`, `Inductor`
- Semiconductors: `Diode`, `LED` (LED is all-caps), `NPN`, `PNP`, `OpAmp`
- Wiring: `Ground`, `Dot` (junction)
- Unsure of a name? List everything:
  `python3 -c "import schemdraw.elements as e; print([n for n in dir(e) if not n.startswith('_')])"`

## Labels

ASCII labels (values like `330Ω`, `9V`, `LED`) are verified. If the user wants 繁體中文 labels in the figure, test-render and vision-check the glyphs before delivering — CJK font coverage in the SVG rasterizer is unverified.
