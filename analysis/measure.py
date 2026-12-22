#name=analysis/measure
#help=measure
# minimum and maximum are the corners of the cell bounding box.
# areaLayer sums the shapes on one layer, in database units squared.
# A 2000 by 1000 box has area 2000000.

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
cell.cellName = "measure"
cell.addBox(100, 50, 2000, 1000, 1)

if cell.minimum().x() != 100 or cell.minimum().y() != 50:
    fail("minimum")
if cell.maximum().x() != 2100 or cell.maximum().y() != 1050:
    fail("maximum")
area = cell.areaLayer(1)
if abs(area - 2000000) > 1:
    fail("area " + str(area))
print("ok: measure")
