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
    ViewSize=[1625, 1069],
    InteractionMode='2D',
    AxesGrid='Grid Axes 3D Actor',
    CameraParallelProjection=1,
    CameraViewUp=[0.0, 1.0, 0.0],
    UseColorPaletteForBackground=0,
    BackgroundColorMode='Single Color',
    Background=[0.95, 0.96, 0.98],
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

# PARIS = (48.8566° N, 2.3522° E)
# GRENOBLE = (45.1667° N, 5.7167° E)

# read file path from CLI argument
if len(sys.argv) < 5:
    print("Usage: pvpython projetParaview.py <nomdeFichier> [long lat t1 t2 ...]")
    sys.exit(1)

file_path = os.path.abspath(sys.argv[1])
lon = float(sys.argv[2])
lat = float(sys.argv[3])
temps = [float(t) for t in sys.argv[4:]]

# create a new 'NetCDF Reader'
outputnc = NetCDFReader(registrationName='output.nc', FileName=[file_path])
outputnc.Set(
    Dimensions='(latitude, longitude)',
    SphericalCoordinates=0,
)

# execute the reader so we can query the actual grid extent [imin, imax, jmin, jmax, kmin, kmax]
outputnc.UpdatePipeline()
extent = list(outputnc.GetDataInformation().GetExtent())

# create a new 'Calculator'
calculatorTemp = Calculator(registrationName='CalculatorTemp', Input=outputnc)
calculatorTemp.Set(
    ResultArrayName='Celsius',
    Function='t2m - 273',
)

# create a new 'Extract Subset'
extractSubset1 = ExtractSubset(registrationName='ExtractSubset1', Input=calculatorTemp)
extractSubset1.Set(
    VOI=extent,
    SampleRateI=40,
    SampleRateJ=40,
)

# drop invalid/missing border cells outside the AROME footprint (-273 C padding)
validTemp = Threshold(registrationName='ValidTemp', Input=extractSubset1)
validTemp.Set(
    Scalars=['POINTS', 'Celsius'],
    LowerThreshold=-50.0,
    UpperThreshold=100.0,
)

# create a new 'Extract Surface'
extractSurface1 = ExtractSurface(registrationName='ExtractSurface1', Input=validTemp)

# create a new 'Triangulate'
triangulate1 = Triangulate(registrationName='Triangulate1', Input=extractSurface1)

# create a new 'Loop Subdivision'
loopSubdivision1 = LoopSubdivision(registrationName='LoopSubdivision1', Input=triangulate1)
loopSubdivision1.NumberofSubdivisions = 3

# create a new 'Contour'
contour3 = Contour(registrationName='Contour3', Input=loopSubdivision1)
contour3.Set(
    ContourBy=['POINTS', 'Celsius'],
    Isosurfaces=temps,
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
    VOI=extent,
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
    UpperThreshold=50.0,
)

# ----------------------------------------------------------------
# setup the visualization in view 'renderView1'
# ----------------------------------------------------------------

# show data from loopSubdivision1 (calculatorTemp stays hidden)
loopSubdivision1Display = Show(loopSubdivision1, renderView1, 'GeometryRepresentation')

# compute valid temperature range from the current file
validTemp.UpdatePipeline()
t_min, t_max = validTemp.PointData['Celsius'].GetRange()

# get color transfer function/color map for 'Celsius' (continuous weather preset)
celsiusLUT = GetColorTransferFunction('Celsius')
celsiusLUT.Discretize = 0
celsiusLUT.ApplyPreset('Spectral_lowBlue', True)
celsiusLUT.RescaleTransferFunction(t_min, t_max)

# trace defaults for the display properties.
loopSubdivision1Display.Set(
    Representation='Surface',
    ColorArrayName=['POINTS', 'Celsius'],
    LookupTable=celsiusLUT,
    DataAxesGrid='Grid Axes Representation',
    PolarAxes='Polar Axes Representation',
)

# init the 'Piecewise Function' selected for 'OSPRayScaleFunction'
#calculatorTempDisplay.OSPRayScaleFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
#calculatorTempDisplay.ScaleTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
#calculatorTempDisplay.OpacityTransferFunction.Points = [37.35310363769531, 0.0, 0.5, 0.0, 276.8288269042969, 1.0, 0.5, 0.0]

# show data from contour3
contour3Display = Show(contour3, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
contour3Display.Set(
    Representation='Surface',
    AmbientColor=[0.15, 0.15, 0.15],
    ColorArrayName=['POINTS', ''],
    DiffuseColor=[0.15, 0.15, 0.15],
    Opacity=0.75,
    Translation=[0.0, 0.0, 0.02],
    LineWidth=1.5,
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
    AmbientColor=[0.08, 0.12, 0.18],
    DiffuseColor=[0.08, 0.12, 0.18],
    Opacity=0.85,
    ColorArrayName=[None, ''],
    Translation=[0.0, 0.0, 0.03],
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
    TitleColor=[0.1, 0.1, 0.1],
    LabelColor=[0.1, 0.1, 0.1],
)

# set color bar visibility
celsiusLUTColorBar.Visibility = 1

# show color legend
loopSubdivision1Display.SetScalarBarVisibility(renderView1, True)

# ----------------------------------------------------------------
# setup color maps and opacity maps used in the visualization
# note: the Get..() functions create a new object, if needed
# ----------------------------------------------------------------

# get opacity transfer function/opacity map for 'Celsius'
celsiusPWF = GetOpacityTransferFunction('Celsius')
celsiusPWF.RescaleTransferFunction(t_min, t_max)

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
RenderAllViews()
#
## Interact with the view, usefull when running from pvpython

# IMAGE 1
renderView1.ResetCamera()
Render()

os.makedirs("results", exist_ok=True) 
SaveScreenshot("results/meteo_full.png", renderView1, ImageResolution=[1625, 1069])
Interact(renderView1)

# IMAGE 2
extractSubset1.SampleRateI = 25
extractSubset1.SampleRateJ = 25
extractSubset2.SampleRateI = 20
extractSubset2.SampleRateJ = 20
glyph1.ScaleFactor = 0.03

renderView1.CameraPosition = [lon, lat, 50.0]
renderView1.CameraFocalPoint = [lon, lat, 0.0]
renderView1.CameraViewUp = [0.0, 1.0, 0.0]
renderView1.CameraParallelScale = 2.0 

Render()
#
## Save a screenshot of the active view
SaveScreenshot("results/meteo_zoom.png", renderView1, ImageResolution=[1625, 1069])
Interact(renderView1)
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