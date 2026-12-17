# state file generated using paraview version 6.2.1
import os
import sys
import paraview
paraview.compatibility.major = 6
paraview.compatibility.minor = 2

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# ----------------------------------------------------------------
# setup views used in the visualization
# ----------------------------------------------------------------

# Create a new 'Render View'
renderView1 = CreateView('RenderView')
renderView1.Set(
    ViewSize=[1852, 1164],
    InteractionMode='2D',
    AxesGrid='Grid Axes 3D Actor',
    CenterOfRotation=[2.0, 46.45000076293945, 0.0],
    CameraPosition=[2.0, 46.45000076293945, 93.8],
    CameraFocalPoint=[2.0, 46.45000076293945, 0.0],
)

SetActiveView(None)

# ----------------------------------------------------------------
# setup view layouts
# ----------------------------------------------------------------

# create new layout object 'Layout #1'
layout1 = CreateLayout(name='Layout #1')
layout1.AssignView(0, renderView1)
layout1.SetSize(1852, 1164)

# ----------------------------------------------------------------
# restore active view
SetActiveView(renderView1)
# ----------------------------------------------------------------

# ----------------------------------------------------------------
# setup the data processing pipelines
# ----------------------------------------------------------------

# create a new 'NetCDF Reader'
base_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
nc_path = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(base_dir, 'output.nc')
outputnc = NetCDFReader(registrationName='output.nc', FileName=[nc_path])
outputnc.Set(
    Dimensions='(latitude, longitude)',
    SphericalCoordinates=0,
)

# create a new 'Calculator'
calculator1 = Calculator(registrationName='Calculator1', Input=outputnc)
calculator1.Set(
    ResultArrayName='celsius',
    Function='t2m-273',
)

# create a new 'Extract Subset'
extractSubset1 = ExtractSubset(registrationName='ExtractSubset1', Input=calculator1)
extractSubset1.Set(
    VOI=[0, 2800, 0, 1790, 0, 0],
    SampleRateI=100,
    SampleRateJ=100,
)

# create a new 'Extract Surface'
extractSurface1 = ExtractSurface(registrationName='ExtractSurface1', Input=extractSubset1)

# create a new 'Triangulate'
triangulate1 = Triangulate(registrationName='Triangulate1', Input=extractSurface1)

# create a new 'Loop Subdivision'
loopSubdivision1 = LoopSubdivision(registrationName='LoopSubdivision1', Input=triangulate1)
loopSubdivision1.NumberofSubdivisions = 3

# create a new 'Contour'
contour1 = Contour(registrationName='Contour1', Input=loopSubdivision1)
contour1.Set(
    ContourBy=['POINTS', 'celsius'],
    Isosurfaces=[0.0, 5.0, 10.0],
    PointMergeMethod='Uniform Binning',
)

# ----------------------------------------------------------------
# setup the visualization in view 'renderView1'
# ----------------------------------------------------------------

# show data from calculator1
calculator1Display = Show(calculator1, renderView1, 'RectilinearGridRepresentation')

# get color transfer function/color map for 'celsius'
celsiusLUT = GetColorTransferFunction('celsius')
celsiusLUT.Set(
    RGBPoints=GenerateRGBPoints(
        range_min=-14.874978982346988,
        range_max=17.746612548828125,
    ),
    ScalarRangeInitialized=1.0,
)

# trace defaults for the display properties.
calculator1Display.Set(
    Representation='Surface',
    ColorArrayName=['POINTS', 'celsius'],
    LookupTable=celsiusLUT,
    DataAxesGrid='Grid Axes Representation',
    PolarAxes='Polar Axes Representation',
)

# init the 'Piecewise Function' selected for 'OSPRayScaleFunction'
calculator1Display.OSPRayScaleFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
calculator1Display.ScaleTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
calculator1Display.OpacityTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# show data from contour1
contour1Display = Show(contour1, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
contour1Display.Set(
    Representation='Surface',
    ColorArrayName=['POINTS', ''],
    LineWidth=5.0,
    DataAxesGrid='Grid Axes Representation',
    PolarAxes='Polar Axes Representation',
)

# init the 'Piecewise Function' selected for 'OSPRayScaleFunction'
contour1Display.OSPRayScaleFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
contour1Display.ScaleTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
contour1Display.OpacityTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# setup the color legend parameters for each legend in this view

# get color legend/bar for celsiusLUT in view renderView1
celsiusLUTColorBar = GetScalarBar(celsiusLUT, renderView1)
celsiusLUTColorBar.Set(
    Title='celsius',
    ComponentTitle='',
)

# set color bar visibility
celsiusLUTColorBar.Visibility = 1

# show color legend
calculator1Display.SetScalarBarVisibility(renderView1, True)

# ----------------------------------------------------------------
# setup color maps and opacity maps used in the visualization
# note: the Get..() functions create a new object, if needed
# ----------------------------------------------------------------

# get opacity transfer function/opacity map for 'celsius'
celsiusPWF = GetOpacityTransferFunction('celsius')
celsiusPWF.Set(
    Points=[-14.874978982346988, 0.0, 0.5, 0.0, 17.746612548828125, 1.0, 0.5, 0.0],
    ScalarRangeInitialized=1,
)

# ----------------------------------------------------------------
# setup animation scene, tracks and keyframes
# note: the Get..() functions create a new object, if needed
# ----------------------------------------------------------------

# get the time-keeper
timeKeeper1 = GetTimeKeeper()

# initialize the timekeeper

# get time animation track
timeAnimationCue1 = GetTimeTrack()

# initialize the animation track

# get animation scene
animationScene1 = GetAnimationScene()

# initialize the animation scene
animationScene1.Set(
    ViewModules=renderView1,
    Cues=timeAnimationCue1,
    AnimationTime=1112884.0,
    StartTime=1112884.0,
    EndTime=1112885.0,
    PlayMode='Snap To TimeSteps',
)

# initialize the animation scene

# ----------------------------------------------------------------
# restore active source
SetActiveSource(None)
# ----------------------------------------------------------------

# ----------------------------------------------------------------
# setup camera links
# ----------------------------------------------------------------


##--------------------------------------------
## You may need to add some code at the end of this python script depending on your usage, eg:
#
## Render all views to see them appears
# RenderAllViews()
#
## Interact with the view, usefull when running from pvpython
Interact()
#
## Save a screenshot of the active view
# SaveScreenshot("path/to/screenshot.png")
#
## Save a screenshot of a layout (multiple splitted view)
# SaveScreenshot("path/to/screenshot.png", GetLayout())
#
## Save all "Extractors" from the pipeline browser
# SaveExtracts()
#
## Save a animation of the current active view
# SaveAnimation()
#
## Please refer to the documentation of paraview.simple
## https://www.paraview.org/paraview-docs/nightly/python/
##--------------------------------------------