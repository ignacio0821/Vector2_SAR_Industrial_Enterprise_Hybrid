# Multi-Vendor Edge Gateway Configuration Profiles

## Overview
Standardized device profile dictionary schema passed into `ConnectHandler(**device_profile)`.

## Profile Schema
```yaml
device_type: cisco_ios
host: 10.0.0.1
username: "\${EDGE_USER}"
password: "\${EDGE_PASS}"
conn_timeout: 5
```
*Note: Credentials are injected exclusively via environment variables and audited via `.secrets.baseline`.*
