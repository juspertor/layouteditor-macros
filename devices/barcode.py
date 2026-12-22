#name=devices/barcode
#help=barcode
# setCode128 selects the encoding. data is the text to encode.
# placeBarcode draws one box per bar between the two corners, on the
# active layer. A correct run adds more than one box.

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
cell.cellName = "barcode"

drawing.activeLayer = 1
opened.barcodeTool.setCode128()
opened.barcodeTool.data = "LE"
opened.barcodeTool.placeBarcode(point(0, 0), point(4000, 800))

cell.selectAll()
if cell.countSelectBox() < 2:
    fail("bars " + str(cell.countSelectBox()))
print("ok: barcode")
