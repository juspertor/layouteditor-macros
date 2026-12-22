#name=editing/transform
#help=transform
# selectAll marks every element. moveSelect shifts that selection.
# scaleSelect grows it about a pivot. rotateSelect turns it about a
# pivot and keeps the area. A correct run starts at x = 0, moves to
# x = 500, scales the width from 1000 to 2000, then still has one box
# of the same area.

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
cell.cellName = "transform"
cell.addBox(0, 0, 1000, 400, 1)

cell.selectAll()
cell.moveSelect(point(500, 0))
if cell.minimum().x() != 500 or cell.maximum().x() != 1500:
    fail("move")

cell.selectAll()
cell.scaleSelect(point(500, 0), 2)
if cell.minimum().x() != 500 or cell.maximum().x() != 2500:
    fail("scale")
if cell.maximum().y() != 800:
    fail("height")

area_before = cell.areaSelected()
cell.selectAll()
cell.rotateSelect(90, point(500, 0))
area_after = cell.areaSelected()
if abs(area_after - area_before) > 1:
    fail("area")
cell.selectAll()
if cell.countSelectBox() != 1:
    fail("box")
print("ok: transform")
