# Chaos Engineering & Fault Injection Matrix

## Overview
Offline fault-injection scenarios validated via 	ests/mock_edge_harness.py and 	ests/test_industrial_enterprise_hybrid.py.

| Fault Vector | Injected Condition | Expected System Response |
| :--- | :--- | :--- |
| **Compass / Gimbal Drift** | zimuth_offset = ±15.1° | Raises CompassCalDriftError immediately |
| **Cold Edge Link Outage** | ConnectionError with empty cache | Raises OffboardTimeoutError |
| **Degraded Edge Link Outage** | ConnectionError with warm cache | Returns 	elemetry_cache["fallback"] tuple |
| **Premature CoT Broadcast** | mailbox_triggered = False | Suppresses XML output ("") |
