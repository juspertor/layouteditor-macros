#name=analysis/labels
#help=labels
# str writes the loop index into the text. The text is a separate
# element on layer 2, so it can be counted without counting the boxes.
# A correct run has four boxes and four texts.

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
cell.cellName = "labels"

for i in range(4):
    cell.addBox(i * 1000, 0, 200, 200, 1)
    cell.addText(2, point(i * 1000, 300), str(i))

cell.selectAll()
if cell.countSelectBox() != 4 or cell.countSelectText() != 4:
    fail("count")
print("ok: labels")
