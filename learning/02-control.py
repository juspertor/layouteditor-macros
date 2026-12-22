#name=learning/02-control
#help=02 control
# Learning Python for LayoutScript: control flow.
#
# if chooses a branch. for walks a range and leaves i one past the last
# index. while then sees that i is already n, so it does not add a
# fifth box. A correct run leaves four boxes and stops at x = 1000.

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
cell.cellName = "control"

n = 4
i = 0
if n > 0:
    for step in range(n):
        cell.addBox(step * 300, 0, 100, 100, 1)
        i = step + 1
else:
    fail("empty")

# i is already n, so this loop does not add a fifth box.
while i < n:
    cell.addBox(i * 300, 200, 100, 100, 1)
    i = i + 1

cell.selectAll()
if cell.countSelectBox() != 4:
    fail("count " + str(cell.countSelectBox()))
if cell.maximum().x() != 1000:
    fail("extent")
print("ok: 02-control")
