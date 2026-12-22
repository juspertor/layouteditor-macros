#name=analysis/drc-width
#help=drc width
# The narrow box is 100 wide. The wide box is 1000 wide. minimumSize
# checks every shape on the layer against 400. Graphical markers and
# the violation list stay off so the script can run with no window.
# A correct run records exactly one violation.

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


opened = window()
drawing = opened.drawing
drawing.newCell()
cell = drawing.currentCell
cell.cellName = "drc-width"
cell.addBox(0, 0, 100, 100, 1)
cell.addBox(1000, 0, 1000, 1000, 1)

drawing.activeLayer = 2
opened.drcTool.setGraphical(False)
opened.drcTool.setList(False)
opened.drcTool.setErrorLayerToActiveLayer()
opened.drcTool.ruleName = "min width"
opened.drcTool.minimumSize(400, 1, False, True)

if opened.drcTool.errorCount != 1:
    fail("errors " + str(opened.drcTool.errorCount))
print("ok: drc-width")
