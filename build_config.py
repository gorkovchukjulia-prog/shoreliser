"""Build-time configuration for Shoreliser packaging variants.

PUBLISH_MODE controls the "to publish" build of the plugin: when True, the
advanced Tab 2 fields (Longi scale, Reference raster) are hidden from the panel
and the Longi scale used for calculation is pinned to PUBLISH_LONGI_SCALE.
The full (internal) build keeps the flag off.

The packaging script flips this flag in the copied tree; do not change the
algorithm defaults here.
"""

PUBLISH_MODE = True
PUBLISH_LONGI_SCALE = 20.0

