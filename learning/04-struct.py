#name=learning/04-struct
#help=04 struct
# Learning Python for LayoutScript: a class used as a bundle of values.
#
# C++ has a struct for fields that belong together. Python uses a class
# with attributes for the same job. Pad holds the width, height, and
# pitch of a row of boxes. A correct run stamps three boxes of 200 by
# 400, pitched 800 apart, so the right edge is at x = 1800.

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


class Pad:
    def __init__(self, width, height, pitch):
        self.width = width
        self.height = height
        self.pitch = pitch


def stamp(target, pad, count):
    for i in range(count):
        target.addBox(i * pad.pitch, 0, pad.width, pad.height, 1)
    return count


drawing = window().drawing
drawing.newCell()
cell = drawing.currentCell
cell.cellName = "struct-pad"

pad = Pad(200, 400, 800)
n = stamp(cell, pad, 3)
if n != 3 or pad.width != 200:
    fail("pad")

cell.selectAll()
if cell.countSelectBox() != 3:
    fail("count")
if cell.maximum().x() != 1800 or cell.maximum().y() != 400:
    fail("extent")
print("ok: 04-struct")
