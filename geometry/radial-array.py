#name=geometry/radial-array
#help=radial array
# cos and sin come from the Python math module. The angle is in
# radians. Each reference is placed 2000 database units from the
# origin. A correct run has eight references and no copied boxes in
# the top cell.

import sys
import LayoutScript
from LayoutScript import *
import math as pymath


def window():
    opened = project.currentLayout()
    if opened is None:
        opened = project.newLayout()
    return opened


def fail(message):
    print("FAIL: " + message)
    sys.exit(1)


drawing = window().drawing
leaf = drawing.addCell().thisCell
leaf.cellName = "pip"
leaf.addCircle(1, point(0, 0), 100, 8)

drawing.newCell()
top = drawing.currentCell
top.cellName = "radial"

n = 8
for i in range(n):
    angle = pymath.pi * 2.0 * i / n
    x = int(pymath.cos(angle) * 2000)
    y = int(pymath.sin(angle) * 2000)
    top.addCellref(leaf, point(x, y))

top.selectAll()
if top.countSelectCellref() != 8:
    fail("count")
if top.countSelectBox() != 0:
    fail("box")
if top.maximum().x() < 1900:
    fail("extent")
print("ok: radial-array")
