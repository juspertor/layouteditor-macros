# LayoutEditor macros

C++ macros (`*.layout`) and LayoutScript Python scripts (`*.py`) for the LayoutEditor.

The MIT License applies to the files in this repository. The LayoutEditor itself has its own End User License Agreement: [https://layouteditor.org/info/eula](https://layouteditor.org/info/eula).

Download the LayoutEditor: [https://layouteditor.com/download](https://layouteditor.com/download)

Handbook: [https://layouteditor.org/layoutscript](https://layouteditor.org/layoutscript)

## Macros

| Name | Language | Purpose | File |
| --- | --- | --- | --- |
| learning/01-types | C++ | Types, comments, and main | `learning/01-types.layout` |
| learning/01-types | Python | Types and the layout window | `learning/01-types.py` |
| learning/02-control | C++ | if, for, and while | `learning/02-control.layout` |
| learning/02-control | Python | if, for, and while | `learning/02-control.py` |
| learning/03-functions | C++ | Functions and overloading | `learning/03-functions.layout` |
| learning/03-functions | Python | Functions | `learning/03-functions.py` |
| learning/04-struct | C++ | A Pad struct | `learning/04-struct.layout` |
| learning/04-struct | Python | Grouped values | `learning/04-struct.py` |
| learning/05-class | C++ | A Ring class | `learning/05-class.layout` |
| learning/05-class | Python | A class with a method | `learning/05-class.py` |
| learning/06-references | C++ | References and pointers | `learning/06-references.layout` |
| learning/06-references | Python | Object references | `learning/06-references.py` |
| geometry/cells | C++ | Leaf cell and top cell | `geometry/cells.layout` |
| geometry/cells | Python | Leaf cell and top cell | `geometry/cells.py` |
| geometry/shapes | C++ | Box, polygon, path, circle, ellipse, text | `geometry/shapes.layout` |
| geometry/shapes | Python | Box, polygon, path, circle, ellipse, text | `geometry/shapes.py` |
| geometry/function-shape | C++ | Polygon from a formula | `geometry/function-shape.layout` |
| geometry/function-shape | Python | Polygon from a formula | `geometry/function-shape.py` |
| geometry/arc | C++ | Half-ring polygon | `geometry/arc.layout` |
| geometry/arc | Python | Half-ring polygon | `geometry/arc.py` |
| geometry/grid-array | C++ | Cell reference array | `geometry/grid-array.layout` |
| geometry/grid-array | Python | Cell reference array | `geometry/grid-array.py` |
| geometry/radial-array | C++ | References on a circle | `geometry/radial-array.layout` |
| geometry/radial-array | Python | References on a circle | `geometry/radial-array.py` |
| geometry/zone-plate | C++ | Fresnel zone plate | `geometry/zone-plate.layout` |
| geometry/euler-spiral | C++ | Euler spiral path | `geometry/euler-spiral.layout` |
| geometry/circumference | C++ | Circles along a selected outline | `geometry/circumference.layout` |
| geometry/donut-array | C++ | Array of donuts | `geometry/donut-array.layout` |
| geometry/donut-array | Python | Array of donuts | `geometry/donut-array.py` |
| geometry/polygon-fillet-round | C++ | Round the corners of a polygon | `geometry/polygon-fillet-round.layout` |
| geometry/round-cell-array | C++ | Fill a circle with cell references | `geometry/round-cell-array.layout` |
| geometry/alignment-marks | C++ | Four alignment marks | `geometry/alignment-marks.layout` |
| geometry/vernier-scales | C++ | Pair of vernier scales | `geometry/vernier-scales.layout` |
| geometry/resolution-test-pattern | C++ | Line and space groups | `geometry/resolution-test-pattern.layout` |
| geometry/wafer-map | C++ | Wafer outline, dies, dicing lanes | `geometry/wafer-map.layout` |
| devices/barcode | C++ | Code 128 barcode | `devices/barcode.layout` |
| devices/barcode | Python | Code 128 barcode | `devices/barcode.py` |
| devices/grid-interconnection | C++ | Pad grid and wiring | `devices/grid-interconnection.layout` |
| devices/meander-resistor | C++ | Meander with two pads | `devices/meander-resistor.layout` |
| devices/spiral-inductor | C++ | Rectangular spiral and underpass | `devices/spiral-inductor.layout` |
| devices/mems-comb-drive | C++ | Comb drive with two layers | `devices/mems-comb-drive.layout` |
| devices/microfluidic-channel | C++ | Channel with two ports | `devices/microfluidic-channel.layout` |
| devices/ring-resonator | C++ | Ring and bus waveguide | `devices/ring-resonator.layout` |
| editing/layers | C++ | Layer name and datatype | `editing/layers.layout` |
| editing/layers | Python | Layer name and datatype | `editing/layers.py` |
| editing/transform | C++ | Move, scale, rotate | `editing/transform.layout` |
| editing/transform | Python | Move, scale, rotate | `editing/transform.py` |
| editing/boolean | C++ | Intersection, difference, union | `editing/boolean.layout` |
| editing/boolean | Python | Intersection, difference, union | `editing/boolean.py` |
| editing/group-flatten | C++ | Group into a cell, then flatten | `editing/group-flatten.layout` |
| editing/group-flatten | Python | Group into a cell, then flatten | `editing/group-flatten.py` |
| editing/replace-circles-made-of-path | C++ | Path circles become circles | `editing/replace-circles-made-of-path.layout` |
| editing/select-path-width | C++ | Select paths of one width | `editing/select-path-width.layout` |
| editing/extract-multi-layers | C++ | Keep listed layers | `editing/extract-multi-layers.layout` |
| analysis/measure | C++ | Bounding box and area | `analysis/measure.layout` |
| analysis/measure | Python | Bounding box and area | `analysis/measure.py` |
| analysis/labels | C++ | Text labels on boxes | `analysis/labels.layout` |
| analysis/labels | Python | Text labels on boxes | `analysis/labels.py` |
| analysis/drc-width | C++ | Minimum size check | `analysis/drc-width.layout` |
| analysis/drc-width | Python | Minimum size check | `analysis/drc-width.py` |
| analysis/units | C++ | User units and database units | `analysis/units.layout` |
| analysis/units | Python | User units and database units | `analysis/units.py` |
| analysis/layer-side-by-side | C++ | One cell per used layer | `analysis/layer-side-by-side.layout` |
| analysis/hierarchy | C++ | Print the cell hierarchy | `analysis/hierarchy.layout` |
| analysis/overview | C++ | Place every cell on a grid | `analysis/overview.layout` |
| analysis/label-polygon-vertices | C++ | Label polygon vertices | `analysis/label-polygon-vertices.layout` |
| analysis/inductance-extraction | C++ | Example inductance extraction | `analysis/inductance-extraction.layout` |
| analysis/external-drc | C++ | Import a DRC ASCII report | `analysis/external-drc.layout` |
| analysis/layer-area-density-csv | C++ | Layer area and density as CSV | `analysis/layer-area-density-csv.layout` |
| files/gds-roundtrip | C++ | Save GDSII and open it again | `files/gds-roundtrip.layout` |
| files/gds-roundtrip | Python | Save GDSII and open it again | `files/gds-roundtrip.py` |
| files/tile-layout | C++ | Split a layout into tiles | `files/tile-layout.layout` |
| files/thumbnail | C++ | Write a PNG of the current cell | `files/thumbnail.layout` |
| files/def-to-oas | C++ | Convert DEF and LEF to OASIS | `files/def-to-oas.layout` |
| files/raith-gds-extension | C++ | Read and write Raith GDS data | `files/raith-gds-extension.layout` |

GDSII and OASIS are named only for the file macros that read or write those formats. MEMS and photonics apply to the comb drive and the ring resonator.

## Run in the LayoutEditor

Open the macro in the integrated text editor and press *Execute*. You can also use *Utilities/Macros/Execute Macro*.

## Run from the command line

```bash
layout geometry/alignment-marks.layout
layout --python-inprocess geometry/cells.py
layout --python-external geometry/cells.py
```

The handbook describes these starts: [Starting Macros](https://layouteditor.org/layoutscript/macros-with-c-script/start-macros) and [Scripting in Python](https://layouteditor.org/layoutscript/scripting-in-python/layoutscript-in-python).

## Tests

```bash
tests/run.sh /path/to/layout
```

Macros that need a dialog, a selection, or an input file are marked as a manual test and are not started by this script.

## License

See [LICENSE](LICENSE). The LayoutEditor itself is licensed under its own EULA: [https://layouteditor.org/info/eula](https://layouteditor.org/info/eula).
