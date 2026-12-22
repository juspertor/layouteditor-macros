#name=learning/06-references
#help=06 references
# Learning Python for LayoutScript: object references.
#
# There is no int& and no element pointer type. A name bound to an
# object is a reference to that same object, so alias.setDatatype
# changes the box that shape already points at. shift receives the
# element and rewrites its points. A correct run moves the box from
# x = 0 to x = 250.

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


def shift(shape, dx):
    pts = shape.getPoints()
    moved = pointArray()
    for i in range(pts.size()):
        p = pts.point(i)
        moved.attach(p.x() + dx, p.y())
    shape.setPoints(moved)


drawing = window().drawing
drawing.newCell()
cell = drawing.currentCell
cell.cellName = "references"

shape = cell.addBox(0, 0, 250, 100, 1)
alias = shape
alias.setDatatype(4)
if shape.getDatatype() != 4:
    fail("alias")

item = cell.firstElement
while item is not None:
    current = item.thisElement
    if current is not None and current.isBox():
        shift(current, 250)
    item = item.nextElement

if cell.minimum().x() != 250 or cell.maximum().x() != 500:
    fail("moved")
print("ok: 06-references")
