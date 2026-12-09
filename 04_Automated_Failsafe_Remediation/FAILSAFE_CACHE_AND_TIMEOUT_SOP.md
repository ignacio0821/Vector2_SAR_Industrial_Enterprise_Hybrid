# Automated Fail-Safe Remediation & Degraded Cache SOP

## Overview
Defines deterministic graceful degradation when tactical edge links experience packet loss or SSH timeouts.

## Remediation Hierarchy
1. **Primary Poll:** Live `Netmiko` query updates `telemetry_cache["fallback"]`.
2. **Warm Fallback:** On link drop, `fetch_edge_gateway_coordinates()` automatically serves the last validated coordinates from `telemetry_cache["fallback"]`.
3. **Cold Failure:** If no cached state exists during an outage, raises `OffboardTimeoutError` to trigger safe hold/RTL behavior.
