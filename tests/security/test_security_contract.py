"""Remote-control security contract for this app (docs/security-ratchet.md, "Safe remote control").

The one outbound fetch (the Vertex AI pricing page) goes through `safe_outbound.fetch`, so the
redirect check runs against that helper. The app has no webhook route and no WebSocket, so the
replay and socket-ticket checks do not apply and are not wired in.
"""

from __future__ import annotations

from src.safe_outbound import OutboundRefused, fetch
from tests.security._security_contract import assert_redirect_to_metadata_refused


def test_a_redirect_to_the_metadata_address_is_refused() -> None:
    assert_redirect_to_metadata_refused(lambda url: fetch(url, allow_loopback=True), refused=OutboundRefused)
