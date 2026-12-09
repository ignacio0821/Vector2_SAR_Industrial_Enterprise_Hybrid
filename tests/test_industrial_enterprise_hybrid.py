import asyncio
import xml.etree.ElementTree as ET
from unittest.mock import MagicMock, patch

import pytest

from src.Industrial_Enterprise_Hybrid import (
    CivilianSAR,
    CompassCalDriftError,
    OffboardTimeoutError,
)


def test_azimuth_slider_boundary_safety():
    """Boundary Safety: Enforces [-15.0, +15.0] azimuth limits via descriptor."""
    drone = CivilianSAR()

    drone.azimuth_offset = -15.0
    assert drone.azimuth_offset == -15.0

    drone.azimuth_offset = 15.0
    assert drone.azimuth_offset == 15.0

    with pytest.raises(CompassCalDriftError):
        drone.azimuth_offset = 15.1

    with pytest.raises(CompassCalDriftError):
        drone.azimuth_offset = -15.1


def test_owasp_network_isolation_guard():
    """OWASP Network Isolation Guard: Suppresses CoT XML broadcast until mailbox trigger."""
    drone = CivilianSAR()

    # Isolation boundary active by default (mailbox_triggered == False)
    blocked_payload = drone.serialize_cursor_on_target(33.4484, -112.0740)
    assert blocked_payload == b""

    # Activate operator mailbox release and verify CoT 2.0 XML schema
    drone.mailbox_triggered = True
    released_payload = drone.serialize_cursor_on_target(33.4484, -112.0740)
    assert released_payload != b""

    root = ET.fromstring(released_payload.decode("utf-8"))
    assert root.tag == "event"
    assert root.attrib["version"] == "2.0"
    assert root.attrib["uid"] == "SAR_DRONE_TARGET"
    assert root.attrib["type"] == "a-f-G"

    point = root.find("point")
    assert point is not None
    assert point.attrib["lat"] == "33.4484"
    assert point.attrib["lon"] == "-112.074"


def test_async_failsafe_fallback_and_timeout():
    """Async Fail-Safe Fallback: Uses cached coordinates on link drop or raises OffboardTimeoutError."""
    drone = CivilianSAR()
    profile = {"device_type": "cisco_ios", "host": "10.0.0.1"}

    # 1. Cold cache + simulated Netmiko connection failure -> OffboardTimeoutError
    with patch(
        "src.Industrial_Enterprise_Hybrid.ConnectHandler",
        side_effect=ConnectionError("Edge link unreachable"),
    ):
        with pytest.raises(OffboardTimeoutError):
            asyncio.run(drone.fetch_edge_gateway_coordinates(profile))

    # 2. Warm fallback cache + simulated Netmiko connection failure -> returns cached tuple
    drone.telemetry_cache["fallback"] = (33.4484, -112.0740)
    with patch(
        "src.Industrial_Enterprise_Hybrid.ConnectHandler",
        side_effect=ConnectionError("Edge link unreachable"),
    ):
        result = asyncio.run(drone.fetch_edge_gateway_coordinates(profile))
        assert result == (33.4484, -112.0740)
