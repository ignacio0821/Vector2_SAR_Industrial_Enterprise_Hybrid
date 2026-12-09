# Tri-Tier Architectural Split (`SARDroneBase` -> `CivilianSAR`)

## Overview
Defines the inheritance hierarchy separating academic baseline kinematics (`SARDroneBase`), dual-use tactical/enterprise field gateways (`CivilianSAR`), and hardened defense variants.

## Core Inheritance Layers
- **`SARDroneBase`:** Encapsulates WGS84 geodetic projection math, Ray-Casting DEM terrain intersection, and strict descriptor bounds.
- **`CivilianSAR` (Tier 2 Hybrid):** Extends the base engine with non-blocking `asyncio` + `Netmiko` edge-router polling, fallback telemetry caching, and operator-gated Cursor-on-Target (CoT 2.0) multicast serialization.
