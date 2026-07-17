# Shoreliser

A QGIS plugin for shoreline-change analysis. It wraps a four-step pipeline in a
right-side dock panel (one tab per step) and also registers the four steps as a
Processing provider for batch / Model Builder use.

## Pipeline

| Tab | Step | What it does |
|-----|------|--------------|
| 1 · Prep | Clip & split baseline | Clips the baseline and shoreline layers to the selected beach polygon, splits the baseline into fixed-length segments stored in the longi field, and creates a normalized date_clean field in YYYYMMDD format.. |
| 2 · Hovmöller | Hovmöller diagram | Generates transects from the baseline and creates the shoreline-width and change rasters (Hovmöller), raw and gridded point layers, and a labelled axis grid based on years and longi segments |
| 3 · Zoom | Select and zoom to area | Lets the user draw an area of interest on the map and zooms to the selected extent for detailed analysis. |
| 4 · 3D | Space-time visualisation | Creates a 3D space-time visualization from the shoreline data using an isosurface and generates an offline Plotly HTML with the 3D model and a 2D OSM reference map. |

The reference epoch for the integer day index is **1984-01-01** everywhere
(editable per step). Outputs are temporary layers, auto-loaded into the project,
and each tab pre-fills the next.

## Installation

1. Copy the `shoreliser/` folder into your QGIS profile plugins directory, e.g.
   `C:\Users\<you>\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins\shoreliser`
   — or install the packaged `shoreliser.zip` via
   *Plugins → Manage and Install Plugins → Install from ZIP*.
2. Enable **Shoreliser** in the plugin manager.
3. Click the toolbar icon (or *Plugins → Shoreliser*) to toggle the panel.

Requires QGIS 3.34+ (tested on 3.40 LTR). Dependencies (shapely, numpy, GDAL)
ship with QGIS. Plotly is bundled — no internet needed.

## Usage

Work top-to-bottom through the tabs. In Tab 1 you must **select one feature** in
the beach boundary layer first. In Tab 3, use the extent box to draw the area of
interest over the Hovmöller diagram before running. Results auto-load and feed
the next tab.

## Development

`_e2e_test.py` (repo root) runs the whole pipeline headlessly against
`test_data/`:

```
QT_QPA_PLATFORM=offscreen "C:\Program Files\QGIS 3.40.11\bin\python-qgis-ltr.bat" _e2e_test.py
```
