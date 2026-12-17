# state file generated using paraview version 6.2.1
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
    ViewSize=[1625, 1069],
    InteractionMode='2D',
    AxesGrid='Grid Axes 3D Actor',
    CenterOfRotation=[2.0, 46.45000076293945, 0.0],
    CameraPosition=[6.018258351802081, 44.877241737983624, 64.20057971900106],
    CameraFocalPoint=[6.018258351802081, 44.877241737983624, 0.0],
    CameraViewUp=[0.0057175959505761905, 0.999983654414684, 0.0],
)

SetActiveView(None)

# ----------------------------------------------------------------
# setup view layouts
# ----------------------------------------------------------------

# create new layout object 'Layout #1'
layout1 = CreateLayout(name='Layout #1')
layout1.AssignView(0, renderView1)
layout1.SetSize(1625, 1069)

# ----------------------------------------------------------------
# restore active view
SetActiveView(renderView1)
# ----------------------------------------------------------------

# ----------------------------------------------------------------
# setup the data processing pipelines
# ----------------------------------------------------------------

# create a new 'NetCDF Reader'
outputnc = NetCDFReader(registrationName='output.nc', FileName=['/Users/luizakazawa/Documents/Code/Visu_Donne/jpeg_progressif/jpeg_progressif/ProjetParaview/new/output.nc'])
outputnc.Set(
    Dimensions='(latitude, longitude)',
    SphericalCoordinates=0,
)

# create a new 'Calculator'
calculatorTemp = Calculator(registrationName='CalculatorTemp', Input=outputnc)
calculatorTemp.Set(
    ResultArrayName='Celsius',
    Function='t2m - 273',
)

# create a new 'Extract Subset'
extractSubset1 = ExtractSubset(registrationName='ExtractSubset1', Input=calculatorTemp)
extractSubset1.Set(
    VOI=[0, 2800, 0, 1790, 0, 0],
    SampleRateI=50,
    SampleRateJ=50,
)

# create a new 'Extract Surface'
extractSurface1 = ExtractSurface(registrationName='ExtractSurface1', Input=extractSubset1)

# create a new 'Triangulate'
triangulate1 = Triangulate(registrationName='Triangulate1', Input=extractSurface1)

# create a new 'Loop Subdivision'
loopSubdivision1 = LoopSubdivision(registrationName='LoopSubdivision1', Input=triangulate1)

# create a new 'Contour'
contour3 = Contour(registrationName='Contour3', Input=loopSubdivision1)
contour3.Set(
    ContourBy=['POINTS', 'Celsius'],
    Isosurfaces=[10.0],
    PointMergeMethod='Uniform Binning',
)

# create a new 'Calculator'
calculatorWind = Calculator(registrationName='CalculatorWind', Input=outputnc)
calculatorWind.Set(
    ResultArrayName='WindVectors',
    Function='u10 * iHat + v10 * jHat',
)

# create a new 'Extract Subset'
extractSubset2 = ExtractSubset(registrationName='ExtractSubset2', Input=calculatorWind)
extractSubset2.Set(
    VOI=[0, 2800, 0, 1790, 0, 0],
    SampleRateI=80,
    SampleRateJ=80,
)

# create a new 'Glyph'
glyph1 = Glyph(registrationName='Glyph1', Input=extractSubset2,
    GlyphType='2D Glyph')
glyph1.Set(
    OrientationArray=['POINTS', 'WindVectors'],
    ScaleArray=['POINTS', 'WindVectors'],
    ScaleFactor=0.1,
    GlyphTransform='Transform2',
    GlyphMode='All Points',
)

# create a new 'Threshold'
threshold1 = Threshold(registrationName='Threshold1', Input=glyph1)
threshold1.Set(
    Scalars=['POINTS', 'WindVectors'],
    LowerThreshold=2.77,
    UpperThreshold=10.692359446169515,
)

# ----------------------------------------------------------------
# setup the visualization in view 'renderView1'
# ----------------------------------------------------------------

# show data from calculatorTemp
calculatorTempDisplay = Show(calculatorTemp, renderView1, 'RectilinearGridRepresentation')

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
calculatorTempDisplay.Set(
    Representation='Surface',
    ColorArrayName=['POINTS', 'Celsius'],
    LookupTable=celsiusLUT,
    DataAxesGrid='Grid Axes Representation',
    PolarAxes='Polar Axes Representation',
)

# init the 'Piecewise Function' selected for 'OSPRayScaleFunction'
calculatorTempDisplay.OSPRayScaleFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
calculatorTempDisplay.ScaleTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
calculatorTempDisplay.OpacityTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# show data from contour3
contour3Display = Show(contour3, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
contour3Display.Set(
    Representation='Surface',
    AmbientColor=[1.0, 0.0, 1.0],
    ColorArrayName=['POINTS', ''],
    DiffuseColor=[1.0, 0.0, 1.0],
    LineWidth=2.0,
    DataAxesGrid='Grid Axes Representation',
    PolarAxes='Polar Axes Representation',
)

# init the 'Piecewise Function' selected for 'OSPRayScaleFunction'
contour3Display.OSPRayScaleFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
contour3Display.ScaleTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
contour3Display.OpacityTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# show data from threshold1
threshold1Display = Show(threshold1, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
threshold1Display.Set(
    Representation='Surface',
    ColorArrayName=[None, ''],
    DataAxesGrid='Grid Axes Representation',
    PolarAxes='Polar Axes Representation',
)

# init the 'Piecewise Function' selected for 'OSPRayScaleFunction'
threshold1Display.OSPRayScaleFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
threshold1Display.ScaleTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
threshold1Display.OpacityTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# setup the color legend parameters for each legend in this view

# get color legend/bar for celsiusLUT in view renderView1
celsiusLUTColorBar = GetScalarBar(celsiusLUT, renderView1)
celsiusLUTColorBar.Set(
    WindowLocation='Upper Left Corner',
    Title='Celsius',
    ComponentTitle='',
)

# set color bar visibility
celsiusLUTColorBar.Visibility = 1

# show color legend
calculatorTempDisplay.SetScalarBarVisibility(renderView1, True)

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
SetActiveSource(glyph1)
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
# Interact()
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