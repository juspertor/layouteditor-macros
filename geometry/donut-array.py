#name=geometry/donut-array
#help=Draw an array of donuts with changing inner and outer radius.

# Purpose: build a 5 by 5 array of donuts by merging two spirals and a path.
# Parameters: nx=5, ny=5, stepX=4000, stepY=3900, radiusouter=1000,
# radiusinner=500, radiusStep=50.
# Units: database units.
# The result is written to a temporary GDS file, not to the home folder.

import os
import tempfile
import LayoutScript
from LayoutScript import *

l=project.currentLayout()
if l is None:
    l=project.newLayout()

dr=l.drawing

dr.currentCell.cellName="python_example_donuts"

nx=5
ny=5
sizeStart=200
sizeStep=100
stepX=4000
stepY=3900
radiusouter=1000
radiusinner=500
radiusStep=50

for x in range (0,nx):
        for y in range (0,ny):
                dr.activeLayer=10
                dr.point(x*stepX,y*stepY)
                dr.point(x*stepX,y*stepY+radiusouter+radiusStep*y)
                dr.point(x*stepX,y*stepY+radiusouter+radiusStep*y)
                dr.spiral()
                dr.currentCell.firstElement.thisElement.selectAll()
                dr.point(x*stepX,y*stepY)
                dr.point(x*stepX,y*stepY+radiusinner+radiusStep*x)
                dr.point(x*stepX,y*stepY+radiusinner+radiusStep*x)
                dr.spiral()
                dr.currentCell.firstElement.thisElement.selectAll()
                dr.point(x*stepX,y*stepY+radiusinner+radiusStep*x)
                dr.point(x*stepX,y*stepY+radiusouter+radiusStep*y)
                dr.path()
                dr.currentCell.firstElement.thisElement.selectAll()
                dr.mergeSelect()
                dr.closeToPolygon()
                dr.deselectAll()

path=os.path.join(tempfile.gettempdir(),"layouteditor-macros-donut-array.gds")
l.drawing.saveFile(path)
print("Python script completed")
