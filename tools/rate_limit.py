"""Redis sliding-window rate limiter and fail-closed readiness helpers for ClaraVeil."""

from __future__ import annotations

import math
import time
import uuid
from dataclasses import dataclass
from typing import Protocol


class SortedSetClient(Protocol):
    """Minimal Redis-compatible sorted-set interface for testable rate limiting."""

    def zremrangebyscore(self, name: str, min_score: float | str, max_score: float | str) -> int: ...
    def zcard(self, name: str) -> int: ...
    def zadd(self, name: str, mapping: dict[str, float]) -> int: ...
    def expire(self, name: str, time_seconds: int) -> bool: ...


@dataclass(frozen=True)
class RateLimitResult:
    allowed: bool
    limit: int
    remaining: int
    retry_after_seconds: int


def check_sliding_window(
    client: SortedSetClient,
    key: str,
    limit: int = 60,
    window_seconds: int = 60,
    now: float | None = None,
) -> RateLimitResult:
    """Enforce a Redis sorted-set sliding window limit."""
    if not key or not key.strip():
        raise ValueError("key must be a non-empty string")
    if limit <= 0:
        raise ValueError("limit must be positive")
    if window_seconds <= 0:
        raise ValueError("window_seconds must be positive")

    ts = float(time.time() if now is None else now)
    window_start = ts - float(window_seconds)
    bucket = f"claraveil:rl:{key.strip()}"

    client.zremrangebyscore(bucket, "-inf", window_start)
    current = int(client.zcard(bucket))
    if current >= limit:
        retry_after = max(1, math.ceil(window_seconds))
        return RateLimitResult(
            allowed=False,
            limit=limit,
            remaining=0,
            retry_after_seconds=retry_after,
        )

    member = f"{ts:.6f}:{uuid.uuid4().hex}"
    client.zadd(bucket, {member: ts})
    client.expire(bucket, window_seconds + 1)
    return RateLimitResult(
        allowed=True,
        limit=limit,
        remaining=max(0, limit - current - 1),
        retry_after_seconds=0,
    )


def validate_runtime_secrets(jwt_secret: str | None) -> None:
    """Fail closed if the signing secret is missing or shorter than 32 characters."""
    if not jwt_secret or len(jwt_secret.strip()) < 32:
        raise RuntimeError("JWT_SECRET must be set to at least 32 characters")
