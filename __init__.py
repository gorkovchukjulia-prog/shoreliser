"""Shoreline Hovmöller Analysis plugin.

QGIS calls classFactory(iface) to instantiate the plugin.
"""


def classFactory(iface):
    from .plugin import ShorelineHovmollerPlugin
    return ShorelineHovmollerPlugin(iface)
