# Asynchronous Netmiko Edge Gateway Architecture

## Overview
Prevents blocking SSH/CLI I/O from stalling high-frequency flight supervision loops on companion computers.

## Execution Pattern
- Wraps synchronous `Netmiko` `ConnectHandler` calls inside `asyncio.get_running_loop().run_in_executor(...)`.
- Executes `show gps tracking spatial` across multi-vendor field gateways and parses YAML/NMEA telemetry into `(lat, lon)` coordinate tuples.
