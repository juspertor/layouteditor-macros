# Parametric Shape Library

The Parametric Shape Library is a set of schematic components that draw layout from parameters. Each component has a symbol, a parameter list in `shapes.lel`, and a LayoutEditor macro in `shapes/` that builds the cell. All 46 shapes are included from version 20261217. Older versions contain 35. Nothing has to be installed. The package is the original. This folder is a copy of LayoutEditor 20261220.

The macros in [`devices/`](../devices/) and [`geometry/`](../geometry/) are single examples. The shapes here are parametric cells for the SchematicEditor. With the `#parameter` defaults at the top of each macro they also run on their own.

Handbook: [Parametric Shape Library](https://layouteditor.org/schematiceditor/libraries/parametric-shape-library) and [Components](https://layouteditor.org/schematiceditor/creating-schematics/components).

The images below are screenshots from LayoutEditor 20261220. Most macros ran with their own defaults. The `label_array` and `nonius` pictures are crops of those default runs. `circular_arc` and `s-bend-arc` follow the setup value for circle resolution, in degrees per point; those two pictures were taken with a resolution of 1 degree instead of the default 5.

## Alignment and metrology

| Image | Name | Purpose | Parameters | File |
| --- | --- | --- | --- | --- |
| ![alignmentmark1](images/alignmentmark1.png) | alignmentmark1 | Cross on two layers with a gap between the arms. | size, thickness, space, layer_1, layer_2 | [shapes/align1.layout](shapes/align1.layout) |
| ![alignmentmark2](images/alignmentmark2.png) | alignmentmark2 | Cross inside a square frame on two layers. | size, thickness, space, boxsize, layer_1, layer_2 | [shapes/align2.layout](shapes/align2.layout) |
| ![nonius](images/nonius.png) | nonius | Vernier scale on two layers. The picture is a crop of the centre of the default scale. | size, nonius, space, steps, layer_1, layer_2 | [shapes/nonius.layout](shapes/nonius.layout) |
| ![siemens_star](images/siemens_star.png) | siemens_star | Radial star used to judge resolution. | radius, arcwidth, arcspace, layer, inside_aperture | [shapes/siemensstar.layout](shapes/siemensstar.layout) |
| ![linewidth_series](images/linewidth_series.png) | linewidth_series, new | Bars whose width increases by a fixed step. | width, step, length, space, count, layer | [shapes/linewidth.layout](shapes/linewidth.layout) |
| ![box_in_box](images/box_in_box.png) | box_in_box, new | Two centered frames on two layers. | outer, inner, frame, layer_1, layer_2 | [shapes/boxinbox.layout](shapes/boxinbox.layout) |
| ![barcode](images/barcode.png) | barcode | Barcode or QR code from a text string. | width, height, text, code, layer | [shapes/barcode.layout](shapes/barcode.layout) |
| ![label_array](images/label_array.png) | label_array | Grid of labels with row and column numbers. The picture is a crop of the first default label. | label, textHeight, spaceX, spaceY, nx, ny, layer, rowFormat, colFormat | [shapes/labelarray.layout](shapes/labelarray.layout) |

## Photonics and optics

| Image | Name | Purpose | Parameters | File |
| --- | --- | --- | --- | --- |
| ![linear_taper](images/linear_taper.png) | linear_taper | Straight waveguide whose width changes from one end to the other. | width1, width2, length, layer | [shapes/lineartaper.layout](shapes/lineartaper.layout) |
| ![arc_taper](images/arc_taper.png) | arc_taper | Taper whose sides follow a curve set by `shape`. | width1, width2, length, shape, layer | [shapes/arctaper.layout](shapes/arctaper.layout) |
| ![s-bend](images/s-bend.png) | s-bend | S-shaped waveguide with a lateral offset. | width, length, step, shape, layer | [shapes/sbend.layout](shapes/sbend.layout) |
| ![s-bend2](images/s-bend2.png) | s-bend2 | S-bend whose path length is given separately. | width, length, step, pathLength, layer | [shapes/sbend2.layout](shapes/sbend2.layout) |
| ![s-bend-arc](images/s-bend-arc.png) | s-bend-arc | S-bend built from circular arcs. The picture uses a circle resolution of 1 degree. | width, length, step, layer | [shapes/sbend-arc.layout](shapes/sbend-arc.layout) |
| ![circular_arc](images/circular_arc.png) | circular_arc, new | Constant-width circular bend. The picture uses a circle resolution of 1 degree. | radius, width, angle, layer | [shapes/circulararc.layout](shapes/circulararc.layout) |
| ![euler_bend](images/euler_bend.png) | euler_bend, new | Bend whose curvature rises and falls along the path. | width, radius, angle, layer | [shapes/eulerbend.layout](shapes/eulerbend.layout) |
| ![circular_lens](images/circular_lens.png) | circular_lens | Lens outline from two circular arcs. | width, height, radius1, radius2, points, layer | [shapes/circularlens.layout](shapes/circularlens.layout) |
| ![parabolic_lens](images/parabolic_lens.png) | parabolic_lens | Lens outline from a parabola. | width, height, parabol, points, layer | [shapes/paraboliclens.layout](shapes/paraboliclens.layout) |
| ![axicon](images/axicon.png) | axicon, new | Linear lens profile that thins toward the edges. | width, height, slope, layer | [shapes/axicon.layout](shapes/axicon.layout) |
| ![zoneplate](images/zoneplate.png) | zoneplate | Fresnel zone plate for a given wavelength and focus. | radius, wavelength, focus, layer, startWithShape, mode, startradius | [shapes/zoneplate.layout](shapes/zoneplate.layout) |
| ![grating](images/grating.png) | grating, new | Parallel bars that can be rotated about the center. | width, space, length, count, angle, layer | [shapes/grating.layout](shapes/grating.layout) |

## MEMS and electrical structures

| Image | Name | Purpose | Parameters | File |
| --- | --- | --- | --- | --- |
| ![coil](images/coil.png) | coil | Circular spiral coil. | radiusinner, width, space, turns, layer | [shapes/coil.layout](shapes/coil.layout) |
| ![square_spiral](images/square_spiral.png) | square_spiral, new | Square spiral with an optional corner chamfer. | inner, width, space, turns, chamfer, layer | [shapes/squarespiral.layout](shapes/squarespiral.layout) |
| ![comb](images/comb.png) | comb | Single comb of fingers on a base. | width, length, space, base, turns, layer | [shapes/comb.layout](shapes/comb.layout) |
| ![combdrive](images/combdrive.png) | combdrive | Pair of interdigitated combs. | width, length, space, base, offset, turns, layer | [shapes/combdrive.layout](shapes/combdrive.layout) |
| ![meander](images/meander.png) | meander | Folded conductor with a given number of turns. | width, space, length, turns, layer | [shapes/meander.layout](shapes/meander.layout) |
| ![chevron](images/chevron.png) | chevron, new | Chevron actuator with angled legs and anchors. | length, width, angle, count, anchor, layer | [shapes/chevron.layout](shapes/chevron.layout) |
| ![folded_spring](images/folded_spring.png) | folded_spring, new | Serpentine spring with anchors on the free ends. | width, length, folds, space, anchor, layer | [shapes/foldedspring.layout](shapes/foldedspring.layout) |
| ![cogwheel](images/cogwheel.png) | cogwheel | Gear with a given number of teeth. | radius1, radius2, layer, teeth | [shapes/cog.layout](shapes/cog.layout) |
| ![perforated_plate](images/perforated_plate.png) | perforated_plate | Plate with a regular grid of holes. | width, height, holewidth, holespace, layer | [shapes/perforatedplate.layout](shapes/perforatedplate.layout) |

## Arrays and test patterns

| Image | Name | Purpose | Parameters | File |
| --- | --- | --- | --- | --- |
| ![checkerboard](images/checkerboard.png) | checkerboard | Checkerboard of squares. | size, nx, ny, layer | [shapes/checkerboard.layout](shapes/checkerboard.layout) |
| ![dot_array](images/dot_array.png) | dot_array | Rectangular grid of circles. | size, space, nx, ny, layer | [shapes/dotarray.layout](shapes/dotarray.layout) |
| ![dot_array_2](images/dot_array_2.png) | dot_array_2 | Hexagonal grid of circles. | size, space, nx, ny, layer | [shapes/dotarray2.layout](shapes/dotarray2.layout) |
| ![dot_array_invers](images/dot_array_invers.png) | dot_array_invers | Plate with a rectangular grid of circular holes. | size, space, nx, ny, layer | [shapes/dotarrayinvers.layout](shapes/dotarrayinvers.layout) |
| ![dot_array_2_invers](images/dot_array_2_invers.png) | dot_array_2_invers | Plate with a hexagonal grid of circular holes. | size, space, nx, ny, layer | [shapes/dotarrayinvers2.layout](shapes/dotarrayinvers2.layout) |
| ![square_array](images/square_array.png) | square_array | Rectangular grid of squares. | size, space, nx, ny, layer | [shapes/squarearray.layout](shapes/squarearray.layout) |
| ![concentric_rings](images/concentric_rings.png) | concentric_rings, new | Nested rings with a clear hole in the center. | radius, width, space, count, layer | [shapes/concentricrings.layout](shapes/concentricrings.layout) |

## Basic shapes

| Image | Name | Purpose | Parameters | File |
| --- | --- | --- | --- | --- |
| ![circle](images/circle.png) | circle | Circle of a given radius. | radius, layer | [shapes/circle.layout](shapes/circle.layout) |
| ![rectangle](images/rectangle.png) | rectangle | Axis-aligned rectangle. | width, height, layer | [shapes/rectangle.layout](shapes/rectangle.layout) |
| ![rounded_rectangle](images/rounded_rectangle.png) | rounded_rectangle, new | Rectangle with circular corners. | width, height, radius, layer | [shapes/roundedrect.layout](shapes/roundedrect.layout) |
| ![ellipse](images/ellipse.png) | ellipse | Ellipse with independent x and y radii. | radiusx, radiusy, layer | [shapes/ellipse.layout](shapes/ellipse.layout) |
| ![donut](images/donut.png) | donut | Ring between an inner and an outer radius. | radiusinner, radiusouter, layer | [shapes/donut.layout](shapes/donut.layout) |
| ![elliptic_donut](images/elliptic_donut.png) | elliptic_donut | Elliptical ring of a given thickness. | radiusX, radiusY, thickness, layer | [shapes/eldonut.layout](shapes/eldonut.layout) |
| ![triangle](images/triangle.png) | triangle | Triangle from three side lengths. | lengtha, lengthb, lengthc, layer | [shapes/triangle.layout](shapes/triangle.layout) |
| ![sector](images/sector.png) | sector | Circular sector of a given angle. | radius, angle, layer | [shapes/sector.layout](shapes/sector.layout) |
| ![regular_polygon](images/regular_polygon.png) | regular_polygon | Regular polygon with a given number of vertices. | radius, layer, vertexes | [shapes/regularpolygon.layout](shapes/regularpolygon.layout) |
| ![star](images/star.png) | star | Star with inner and outer radii. | radius1, radius2, layer, vertexes | [shapes/star.layout](shapes/star.layout) |

## Build your own parametric cell

A parametric cell needs three pieces: the parameter list in the library, default values in the macro, and a macro that reads those values with `iPar()`.

In `shapes.lel` the circle component declares two string parameters and points at the macro:

```
<Component circle>
<Parameter>
<string radius 1um>
<string layer 1>
</Parameter>
<Layout>
[macro]
*	        shapes/circle.layout
</Layout>
```

When the SchematicEditor places this component, `radius` and `layer` are the values the user set. When the same macro runs on its own, those schematic values are absent, so the macro supplies defaults:

```
#parameter radius "100µm"
#parameter layer "1"
```

`iPar("radius")` returns the schematic value if the macro was started from a component, and the `#parameter` default otherwise. `circle.layout` converts that string to database units, builds a cell name, and draws the circle:

```
int radius=databaseunits(iPar("radius"));
int layer=getLayer(iPar("layer"));
string cellname="circle"+userunits(radius)+"_"+layer;
...
layout->drawing->point(0,0);
layout->drawing->point(radius,0);
layout->drawing->circle();
```

`databaseunits()`, `getLayer()` and `userunits()` come from `shapes/shapelib.layout`, which every shape macro includes. If a cell with the same name already exists, the macro reuses it.

To add a cell, copy this pattern: declare the parameters in the `.lel` file, give the macro matching `#parameter` lines, read them with `iPar()`, and point the library layout rule at the macro file.
