# PX4 Offboard Heartbeat & Sensor Assurance Specification

## Overview
Enforces strict temporal and angular invariants prior to executing offboard navigation commands.

## Assurance Controls
- **2Hz Offboard Execution Loop:** Enforces continuous heartbeat frames with time-differencing checks to detect link stalls.
- **AzimuthSliderDescriptor ([-15.0°, +15.0°]):** Validates gimbal/compass azimuth offsets at assignment time and raises CompassCalDriftError if sensor drift exceeds operational limits.
