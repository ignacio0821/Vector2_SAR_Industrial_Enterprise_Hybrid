# OWASP Drone Security & SAR OPSEC Compliance Blueprint

## Controls Implemented
- **Network Isolation Guard:** Prevents unauthorized or premature RF/IP telemetry leakage until explicit operator mailbox confirmation.
- **Input & Sensor Boundary Hardening:** Descriptor-enforced parameter bounds prevent malformed telemetry injection.
- **Repository OPSEC Hygiene:** .gitignore blocks .kml, .kmz, .gpx, .csv, and .env mission artifacts; detect-secrets enforces .secrets.baseline on every commit.
