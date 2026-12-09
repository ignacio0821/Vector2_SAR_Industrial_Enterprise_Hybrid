# Vector2 SAR — Industrial-Enterprise Hybrid Field Deployment Engine

[![CI Status](https://github.com/ignacio0821/Vector2_SAR_Industrial_Enterprise_Hybrid/actions/workflows/lint.yml/badge.svg)](https://github.com/ignacio0821/Vector2_SAR_Industrial_Enterprise_Hybrid/actions/workflows/lint.yml)
[![Security Hygiene](https://img.shields.io/badge/security-detect--secrets%20%7C%20bandit-blue)](https://github.com/ignacio0821/Vector2_SAR_Industrial_Enterprise_Hybrid/security)

![Vector2 SAR Industrial-Enterprise Hybrid](Assets/vector2_sar_hybrid_banner.jpg)

## Overview
An asynchronous sUAS (drone) telemetry, hardware heartbeat supervision, and resilient tactical edge network automation engine engineered for Search & Rescue (SAR) and dual-use industrial field deployments.

## Core Engineering Highlights
- **Bounded Hardware Parameter Enforcement:** Implements Python Descriptors (`AzimuthSliderDescriptor`) and custom exception hierarchies (`DroneApplicationError`, `OffboardTimeoutError`, `CompassCalDriftError`) to guard against sensor/compass drift (`[-15.0°, +15.0°]`) and heartbeat timeouts.
- **Tactical Edge Network Automation:** Combines `asyncio`, XML/YAML telemetry parsing, and `Netmiko` edge-device provisioning to maintain resilient mobile command-post links with graceful cache fallback.
- **OWASP Drone Security Isolation Guard:** Enforces state-machine telemetry isolation (`mailbox_triggered`) prior to Cursor-on-Target (CoT 2.0) XML broadcast.
- **Deterministic Offline Verification:** Ships with an offline `pytest` verification suite (`tests/test_industrial_enterprise_hybrid.py`) and mock edge harness (`tests/mock_edge_harness.py`) for zero-hardware CI validation.

## Repository Architecture
- `00_Design_Blueprints_Pseudocode/` — Tri-tier inheritance specification & pseudocode
- `01_Edge_Telemetry_Architecture/` — Non-blocking `asyncio` + `Netmiko` polling architecture
- `02_Tactical_Network_Layer2_Layer3/` — Dual-use gateway L2/L3 transport & UDP multicast CoT topology
- `03_Sensor_Assurance_Heartbeat_Telemetry/` — 2Hz PX4 offboard heartbeat & descriptor invariants
- `04_Automated_Failsafe_Remediation/` — Degraded telemetry cache & timeout remediation SOP
- `05_Chaos_Engineering_Fault_Injections/` — Offline fault-injection verification matrix
- `06_Packet_MAVLink_Telemetry_Analysis/` — CoT 2.0 XML & NMEA-0183 schema definitions
- `07_Configuration_Matrices/` — Multi-vendor edge gateway YAML profiles
- `08_Field_Deployment_Idempotency/` — Pre-flight companion computer deployment checklist
- `09_Geolocation_Coordinate_Source_Of_Truth/` — WGS84 Ray-Casting DEM & 10m MGRS model
- `10_Comms_Link_Overlay_State_Audit/` — Operator mailbox confirmation state-machine audit
- `11_SAR_OPSEC_Compliance_Blueprints/` — OWASP Drone Security, Zero Trust & OpenSSF reference guides
- `Assets/` — Tactical ray-casting architecture banner
- `src/` — Core asynchronous field engine (`Industrial_Enterprise_Hybrid.py`)
- `tests/` — Automated `pytest` verification suite & mock edge harness

## Ecosystem & Standards Alignment
Engineered for telemetry interoperability with open-source search-and-rescue architectures such as **Open Athena** and volunteer emergency-response workflows like **TEXSAR**, adhering to **OpenSSF** secure software development standards.
