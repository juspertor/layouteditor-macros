#name=geometry/cells
#help=cells
# A leaf cell holds one box. The top cell stores a reference, not a
# copy. depend() returns the cell that reference points at. A correct
# run finds the leaf name through that reference.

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
leaf = drawing.addCell().thisCell
leaf.cellName = "leaf"
leaf.addBox(0, 0, 50, 50, 1)

drawing.newCell()
top = drawing.currentCell
top.cellName = "top"
top.addCellref(leaf, point(1000, 2000))

ref = top.firstElement.thisElement
if ref is None or not ref.isCellref():
    fail("reference")
found = ref.depend()
if found is None or found.cellName != "leaf":
    fail("leaf")
found.selectAll()
if found.countSelectBox() != 1:
    fail("box")
print("ok: cells")
