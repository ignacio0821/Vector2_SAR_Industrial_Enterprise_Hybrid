# Cursor-on-Target (CoT 2.0) XML & NMEA-0183 Schema

## Overview
Standardizes telemetry interchange between sUAS companion computers and tactical mapping clients.

## CoT 2.0 Payload Structure
```xml
<event version="2.0" uid="SAR_DRONE_TARGET" type="a-f-G" time="..." start="..." stale="...">
  <point lat="33.4484" lon="-112.0740" hae="0.0" ce="10.0" le="10.0" />
</event>
```
