#name=files/gds-roundtrip
#help=gds roundtrip
# The file is written in the system temp directory and removed before
# the script returns. After openFile the design is the file just
# written, so the cell is found by name. A correct run still has one
# 400 by 300 box.

import os
import sys
import tempfile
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
cell.cellName = "ROUNDTRIP"
cell.addBox(0, 0, 400, 300, 1)

path = os.path.join(tempfile.gettempdir(), "le-lib-gds-roundtrip.gds")
drawing.saveFile(path)
if not os.path.exists(path):
    fail("missing file")

drawing.openFile(path)
loaded = drawing.findCell("ROUNDTRIP")
if loaded is None:
    fail("cell")
loaded.selectAll()
if loaded.countSelectBox() != 1:
    fail("box")
if loaded.maximum().x() != 400 or loaded.maximum().y() != 300:
    fail("size")

os.remove(path)
print("ok: gds-roundtrip")
