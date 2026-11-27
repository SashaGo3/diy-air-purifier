# DIY air purifier

A quiet bedroom air purifier made from a replacement cylindrical HEPA filter, a 140 mm PC fan and a few 3D-printed parts. No soldering: the 12 V wiring uses a screw-terminal DC jack and Dupont jumpers.

**Illustrated assembly guide with an interactive 3D model:** https://sashago3.github.io/diy-air-purifier/
(English · [Українська](https://sashago3.github.io/diy-air-purifier/uk.html) · [Polski](https://sashago3.github.io/diy-air-purifier/pl.html))

[![3D model of the assembled purifier](docs/img/purifier-3d.png)](https://sashago3.github.io/diy-air-purifier/)

## How it works

The fan sits on top of the filter and pulls air out of the filter's central opening. Air enters through the whole side surface of the filter (HEPA + activated carbon) and leaves upward through the fan. The filter's bottom is closed, so the only path for air goes through the filter media.

An Arctic P14 through a typical filter moves roughly 90–110 m³/h. That is about 4 air changes per hour in a 10 m² bedroom (26 m³).

## What you need

| Part | Notes |
|------|-------|
| Cylindrical HEPA + carbon filter for Xiaomi Mi Air Purifier 2/2S/3/3H/3C/Pro | About 200 mm outer diameter, 293 mm tall, 145 mm top opening, closed bottom. Third-party replacements are fine. Measure yours: the dimensions are parameters in the CAD file. |
| 140 mm PC fan, static-pressure optimized | Designed around the Arctic P14 (3-pin, 1700 rpm). Any 140 mm fan with 124.5 mm hole spacing fits. |
| 3-pin fan speed controller with a knob, 5–12 V | Gelid FC-MC01 or similar. The tray is shaped for a 60 × 26.5 × 18 mm controller. Optional: you can run the fan straight from 12 V. |
| DC barrel jack 5.5/2.1 mm with screw terminals | Panel-mount, about 11.5 mm nose. |
| 12 V DC power adapter, ≥ 0.5 A, center positive | The fan draws about 0.15 A. |
| 2 Dupont male–male jumper wires | Connect the jack to the controller input. |
| Hot glue, electrical tape, optional felt pads | |
| ~100 g PLA | All parts fit a 180 × 180 mm bed (Bambu Lab A1 mini or bigger). |

## Printed parts (`cad/`)

| File | Part |
|------|------|
| `purifier.scad` | Parametric OpenSCAD source for all parts. Open it, use **Window → Customizer** to change dimensions, then render (F6) and export STL. |
| `purifier-a1mini.3mf` | Ready Bambu Studio project for the A1 mini: plate 1 tray, 2 three feet, 3 lid, 4 fan guard. |
| `tray.stl` | 120 × 120 mm square tray under the filter. The controller sticks to the outside of the front wall. The DC jack goes in the back wall. |
| `feet.stl` | 3 clip-on truss feet that hold the filter. Each lip is curved to the filter circle. They print lying flat, without supports. |
| `top.stl` | 160 mm lid/adapter. The 140 mm fan screws onto it and its ring goes into the filter opening. |
| `guard.stl` | Finger guard for the top of the fan. Its pins go into the free corner holes, so no screws are needed. |
| `knob.stl`, `knob-test.stl` | Optional knob extender for the controller and a bore fit test. |

Print settings: PLA, 0.2 mm layers, 2 walls, 10–15 % infill, no supports.

## Wiring

```
12 V adapter → DC jack → 2 Dupont jumpers → controller input → fan
```

On the Gelid input cable: **red (middle) → +**, **grey (edge) → −**, yellow (tach) is not connected. If the fan does not spin, swap + and −. This will not damage anything at 12 V.

Always connect wires with the adapter unplugged. Bare + and − must never touch: wrap the jack terminals with electrical tape.

## Assembly (short version)

1. Print the 4 plates.
2. Push the DC jack into the back-wall hole of the tray from the inside and fix it with hot glue.
3. Connect the jumpers from the jack to the controller input. Tug each wire, then tape the terminals.
4. Stick the controller to the outside of the front wall, knob facing out, and feed its input cable through a slot.
5. Slide the 3 feet onto the tray at the positions shown in the guide. Test-fit the filter, then glue the feet.
6. Screw the fan to the lid, label side down, so that it blows up. Press the guard onto the fan.
7. Put the filter on the feet and the lid on the filter. Run the fan cable down the outside to the controller output.
8. Plug in, turn the knob to maximum, and hold a sheet of paper to the side of the filter: it should be pulled in.

The [online guide](https://sashago3.github.io/diy-air-purifier/) has a drawing for every step, a to-scale plan of the feet positions, and tip-over angles.

Replace the filter every 6–12 months, or sooner if it starts to smell.

## Editing the guide

The site in `docs/` is generated from one Ukrainian source page and translation tables:

```sh
python3 site-src/build.py
```

Edit `site-src/guide.uk.html` and add the matching strings to `site-src/build.py`. The script stops with an error when a string has no translation. The 3D view loads the meshes from `docs/guide-3d/*.json`.

## License

[MIT](LICENSE). Use it, change it, build it. This is a hobby project: build and use it at your own risk.
