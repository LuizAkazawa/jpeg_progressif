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
    AxesGrid='Grid Axes 3D Actor',
    CenterOfRotation=[0.669585108757019, 0.02636183798313141, 0.7159390449523926],
    CameraPosition=[1.0485089660279292, 0.03982553811652275, 1.2669796049475086],
    CameraFocalPoint=[0.6695851087570199, 0.02636183798312817, 0.7159390449523946],
    CameraViewUp=[-0.8206141003916382, 0.105141045269691, 0.5617275663860725],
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
outputnc.Dimensions = '(latitude, longitude)'

# create a new 'Calculator'
calculator1 = Calculator(registrationName='Calculator1', Input=outputnc)
calculator1.Set(
    AttributeType='Cell Data',
    ResultArrayName='monvector',
    Function='u10 * iHat + v10 * jHat',
)

# create a new 'Calculator'
calculator2 = Calculator(registrationName='Calculator2', Input=calculator1)
calculator2.Set(
    AttributeType='Cell Data',
    ResultArrayName='Celsius',
    Function='t2m - 273',
)

# create a new 'Extract Subset'
extractSubset1 = ExtractSubset(registrationName='ExtractSubset1', Input=calculator2)
extractSubset1.Set(
    VOI=[0, 2801, 0, 1791, 0, 0],
    SampleRateI=100,
    SampleRateJ=100,
)

# create a new 'Extract Surface'
extractSurface1 = ExtractSurface(registrationName='ExtractSurface1', Input=extractSubset1)

# create a new 'Triangulate'
triangulate1 = Triangulate(registrationName='Triangulate1', Input=extractSurface1)

# create a new 'Loop Subdivision'
loopSubdivision1 = LoopSubdivision(registrationName='LoopSubdivision1', Input=triangulate1)
loopSubdivision1.NumberofSubdivisions = 4

# create a new 'Contour'
contour2 = Contour(registrationName='Contour2', Input=extractSubset1)
contour2.Set(
    ContourBy=['POINTS', 'Celsius'],
    Isosurfaces=[5.0],
    PointMergeMethod='Uniform Binning',
)

# create a new 'Contour'
contour1 = Contour(registrationName='Contour1', Input=calculator2)
contour1.Set(
    ContourBy=['POINTS', 'Celsius'],
    Isosurfaces=[5.0],
    PointMergeMethod='Uniform Binning',
)

# create a new 'Contour'
contour3 = Contour(registrationName='Contour3', Input=loopSubdivision1)
contour3.Set(
    ContourBy=['POINTS', 'Celsius'],
    Isosurfaces=[5.0, 10.0, 0.0],
    PointMergeMethod='Uniform Binning',
)

# ----------------------------------------------------------------
# setup the visualization in view 'renderView1'
# ----------------------------------------------------------------

# show data from calculator2
calculator2Display = Show(calculator2, renderView1, 'StructuredGridRepresentation')

# get color transfer function/color map for 'Celsius'
celsiusLUT = GetColorTransferFunction('Celsius')
celsiusLUT.Set(
    RGBPoints=GenerateRGBPoints(
        range_min=-14.874978982346988,
        range_max=17.746612548828125,
    ),
    ScalarRangeInitialized=1.0,
)

# trace defaults for the display properties.
calculator2Display.Set(
    Representation='Surface',
    ColorArrayName=['CELLS', 'Celsius'],
    LookupTable=celsiusLUT,
    DataAxesGrid='Grid Axes Representation',
    PolarAxes='Polar Axes Representation',
)

# init the 'Piecewise Function' selected for 'OSPRayScaleFunction'
calculator2Display.OSPRayScaleFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
calculator2Display.ScaleTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
calculator2Display.OpacityTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# show data from contour3
contour3Display = Show(contour3, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
contour3Display.Set(
    Representation='Surface',
    AmbientColor=[0.0, 1.0, 0.0],
    ColorArrayName=['POINTS', ''],
    DiffuseColor=[0.0, 1.0, 0.0],
    LineWidth=4.0,
    DataAxesGrid='Grid Axes Representation',
    PolarAxes='Polar Axes Representation',
)

# init the 'Piecewise Function' selected for 'OSPRayScaleFunction'
contour3Display.OSPRayScaleFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
contour3Display.ScaleTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
contour3Display.OpacityTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# setup the color legend parameters for each legend in this view

# get color legend/bar for celsiusLUT in view renderView1
celsiusLUTColorBar = GetScalarBar(celsiusLUT, renderView1)
celsiusLUTColorBar.Set(
    Title='Celsius',
    ComponentTitle='',
)

# set color bar visibility
celsiusLUTColorBar.Visibility = 1

# show color legend
calculator2Display.SetScalarBarVisibility(renderView1, True)

# ----------------------------------------------------------------
# setup color maps and opacity maps used in the visualization
# note: the Get..() functions create a new object, if needed
# ----------------------------------------------------------------

# get opacity transfer function/opacity map for 'Celsius'
celsiusPWF = GetOpacityTransferFunction('Celsius')
celsiusPWF.Set(
    Points=[-14.874978982346988, 0.0, 0.5, 0.0, 17.746612548828125, 1.0, 0.5, 0.0],
    ScalarRangeInitialized=1,
)

# ----------------------------------------------------------------
# setup animation scene, tracks and keyframes
# note: the Get..() functions create a new object, if needed
# ----------------------------------------------------------------

# get time animation track
timeAnimationCue1 = GetTimeTrack()

# initialize the animation scene

# get the time-keeper
timeKeeper1 = GetTimeKeeper()

# initialize the timekeeper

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

# ----------------------------------------------------------------
# restore active source
SetActiveSource(contour1)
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