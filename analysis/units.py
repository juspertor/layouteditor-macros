#name=analysis/units
#help=units
# userunits is the size of one database unit, measured in user units.
# uuToDBU divides by that size. Setting userunits to 0.001 makes one
# user unit equal 1000 database units. The previous value is restored.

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
previous = drawing.userunits
drawing.userunits = 0.001
dbu = drawing.uuToDBU(1.0)
back = drawing.DBUToUu(1000)
drawing.userunits = previous

if dbu != 1000:
    fail("dbu " + str(dbu))
if abs(back - 1.0) > 0.001:
    fail("back " + str(back))
print("ok: units")
