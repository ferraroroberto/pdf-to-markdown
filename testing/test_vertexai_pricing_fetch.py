"""Pricing fetch — the live page is read through the SSRF-safe helper and every failure is one RuntimeError."""

from __future__ import annotations

import pytest

from src import vertexai_pricing
from src.safe_outbound import OutboundRefused, Response


def _response(status: int, body: bytes = b"") -> Response:
    return Response(status=status, headers={}, body=body, url=vertexai_pricing._PRICING_URL)


def test_refused_fetch_becomes_runtime_error(monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(url: str, **_: object) -> Response:
        raise OutboundRefused("private_address", url)

    monkeypatch.setattr(vertexai_pricing, "fetch", refuse)
    with pytest.raises(RuntimeError, match="Failed to fetch pricing page"):
        vertexai_pricing.fetch_and_cache()


def test_non_200_status_becomes_runtime_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(vertexai_pricing, "fetch", lambda url, **_: _response(503))
    with pytest.raises(RuntimeError, match="HTTP 503"):
        vertexai_pricing.fetch_and_cache()
