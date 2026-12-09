# Geodetic Ray-Casting DEM Coordinate Source of Truth

## Overview
Resolves oblique sUAS camera vectors against Digital Elevation Model (DEM) terrain grids to eliminate flat-earth projection error in mountainous SAR terrain.

## Precision Standard
- Inputs: Aircraft WGS84 `(lat_ac, lon_ac, alt_agl)`, gimbal pitch/roll/yaw, and bounded `azimuth_offset`.
- Output: Terrain-intersected target coordinates formatted to 10m MGRS grid accuracy.
