#name=editing/layers
#help=layers
# Layer names live in the global layer setup, not on the shape.
# layers.number(4) is layer 4. Python has no num array; number() is
# the lookup. Create the layout window first: a new layout loads the
# default names and would replace a name set too early. The datatype
# is stored on the element. A correct run names layer 4 "metal" and
# stores datatype 7 on the box.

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
layers.number(4).name = "metal"
drawing.newCell()
cell = drawing.currentCell
cell.cellName = "layers"
box = cell.addBox(0, 0, 500, 300, 4)
box.setDatatype(7)

if layers.number(4).name != "metal":
    fail("name")
if box.layerNum != 4 or box.getDatatype() != 7:
    fail("datatype")
print("ok: layers")
