#name=learning/05-class
#help=05 class
# Learning Python for LayoutScript: a class with a method.
#
# __init__ is the constructor. draw belongs to the object, so it can
# read self.radius without an extra argument. The method receives the
# cell it should draw into. A correct run adds one circle of radius 400
# centred on the origin.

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


class Ring:
    def __init__(self, radius):
        self.radius = radius

    def draw(self, target, layer):
        target.addCircle(layer, point(0, 0), self.radius, 16)

    def size(self):
        return self.radius


drawing = window().drawing
drawing.newCell()
cell = drawing.currentCell
cell.cellName = "class-ring"

ring = Ring(400)
if ring.size() != 400:
    fail("radius")
ring.draw(cell, 1)

cell.selectAll()
if cell.countSelectCircles() != 1:
    fail("circle")
if cell.maximum().x() < 390 or cell.maximum().x() > 400:
    fail("extent " + str(cell.maximum().x()))
print("ok: 05-class")
