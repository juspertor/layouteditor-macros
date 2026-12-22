#name=geometry/shapes
#help=shapes
# Six constructors cover the shapes a script draws most often. A circle
# and an ellipse are stored as polygons, and the circle still reports
# itself as a circle. A correct run has one box, three polygons, one
# path, one text, and one circle.

import sys
import LayoutScript
from LayoutScript import *


def window():
    opened = project.currentLayout()
    if opened is None:
        opened = project.newLayout()
    return opened


def fail(message):
    print("FAIL: " + message)
    sys.exit(1)


drawing = window().drawing
drawing.newCell()
cell = drawing.currentCell
cell.cellName = "shapes"

cell.addBox(0, 0, 1000, 600, 1)

tri = pointArray()
tri.attach(1500, 0)
tri.attach(2200, 0)
tri.attach(1800, 700)
cell.addPolygon(tri, 1)

line = pointArray()
line.attach(0, 1200)
line.attach(2000, 1600)
path = cell.addPath(line, 1, 80)
if path.getWidth() != 80:
    fail("width")

cell.addCircle(1, point(3000, 300), 250, 16)
cell.addEllipse(1, point(4000, 300), 400, 200)
cell.addText(2, point(0, 2000), "shapes")

cell.selectAll()
if cell.countSelectBox() != 1:
    fail("box")
if cell.countSelectPolygon() != 3:
    fail("polygon")
if cell.countSelectPath() != 1:
    fail("path")
if cell.countSelectText() != 1:
    fail("text")
if cell.countSelectCircles() != 1:
    fail("circle")
print("ok: shapes")
