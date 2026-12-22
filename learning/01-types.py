#name=learning/01-types
#help=01 types
# Learning Python for LayoutScript: types and the layout window.
#
# import LayoutScript loads the same classes a C++ macro uses.
# project.currentLayout() is the open window when Python runs inside
# LayoutEditor. A batch run has no window, so the script falls back to
# project.newLayout(). A correct run draws one box at (1000, 900).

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


count = 6
ok = True
pitch = 6.25
name = "pad"
origin = point(1000, 900)

if not ok:
    fail("flag")
if count != 6:
    fail("count")
if pitch != 6.25:
    fail("pitch")
if name != "pad":
    fail("name")
if origin.x() != 1000 or origin.y() != 900:
    fail("point")

drawing = window().drawing
drawing.newCell()
cell = drawing.currentCell
cell.cellName = "types"
cell.addBox(origin.x(), origin.y(), count * 100, 200, 1)
cell.selectAll()
if cell.countSelectBox() != 1:
    fail("box count")
if cell.minimum().x() != 1000 or cell.minimum().y() != 900:
    fail("origin")
print("ok: 01-types")
