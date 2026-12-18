"""Frames' byte identity, fixed-prefix TTL and input-token billing mechanism."""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import math
from typing import Literal

REQUIRES_GPU_VALIDATION = False
Lifetime = Literal["5m", "1h", "auto"]


@dataclass(frozen=True)
class FrameCall:
    timestamp: float
    tools: bytes
    frame_bytes: bytes
    model: str
    parameters: tuple[str, ...]
    prefix_tokens: int
    uncached_tokens: int = 0


def affinity(call: FrameCall) -> str:
    """Hash the ordered tools, frame bytes and model with unambiguous boundaries."""
    digest = sha256()
    for value in (call.tools, call.frame_bytes, call.model.encode()):
        digest.update(len(value).to_bytes(8, "big"))
        digest.update(value)
    return digest.hexdigest()


def replay(calls: list[FrameCall], lifetime: Lifetime, *, read_price: float = 0.10) -> list[dict]:
    """Replay a single shared prefix per call, with the paper's two write rates.

    Provider entries also depend on non-textual parameters. A warm 5m entry
    read with a 1h request marker retains the original lifetime. The replay
    assumes deterministic affinity and no capacity eviction or lookback miss.
    """
    if lifetime not in {"5m", "1h", "auto"} or not math.isfinite(read_price) or not 0 <= read_price <= 1:
        raise ValueError("invalid lifetime or price")
    cache = {}
    seen = {}
    token_counts = {}
    rows = []
    previous = -math.inf
    for call in calls:
        if (
            not math.isfinite(call.timestamp) or call.timestamp < previous
            or type(call.prefix_tokens) is not int or call.prefix_tokens <= 0
            or type(call.uncached_tokens) is not int or call.uncached_tokens < 0
        ):
            raise ValueError("finite chronological calls and valid token counts required")
        previous = call.timestamp
        key = (affinity(call), call.parameters)
        if token_counts.setdefault(key, call.prefix_tokens) != call.prefix_tokens:
            raise ValueError("inconsistent token count for an identical prefix")
        last = seen.get(key, -math.inf)
        ttl = 3600 if lifetime == "1h" or lifetime == "auto" and call.timestamp - last < 3600 else 300
        warm = key in cache and call.timestamp - cache[key][0] < cache[key][1]
        if warm:
            _, ttl = cache[key]
            read, write = call.prefix_tokens, 0
        else:
            read, write = 0, call.prefix_tokens
        cache[key] = (call.timestamp, ttl)
        seen[key] = call.timestamp
        write_price = 2.0 if ttl == 3600 else 1.25
        rows.append({
            "read": read, "write": write, "uncached": call.uncached_tokens,
            "entry_lifetime_seconds": ttl,
            "cost": call.uncached_tokens + read * read_price + write * write_price,
        })
    return rows


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("Frames replay diagnostic is CPU-only")
    prefix = f"shared rules {seed}".encode()
    calls = [FrameCall(t, b"tools", prefix, "fixed-model", ("medium",), 100) for t in (0, 720, 1200, 2100)]
    auto = replay(calls, "auto")
    short = replay(calls, "5m")
    warm = replay([calls[0], FrameCall(60, b"tools", prefix, "fixed-model", ("medium",), 100)], "auto")
    changed = replay([calls[0], FrameCall(60, b"tools", prefix, "fixed-model", ("high",), 100)], "5m")
    mutated = replay([calls[0], FrameCall(60, b"tools", prefix + b"!", "fixed-model", ("medium",), 100)], "5m")
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "auto_cold_then_upgrade": [r["write"] for r in auto] == [100, 100, 0, 0],
            "third_call_break_even": sum(r["cost"] for r in auto[:3]) < sum(r["cost"] for r in short[:3]),
            "warm_read_retains_short_ttl": warm[1]["read"] == 100 and warm[1]["entry_lifetime_seconds"] == 300,
            "nontext_parameter_miss": changed[1]["write"] == 100,
            "byte_mutation_miss": mutated[1]["write"] == 100,
            "priced_token_ledger": [r["cost"] for r in auto] == [125, 200, 10, 10],
        },
        "metrics": {"fixed_short_cost": sum(r["cost"] for r in short), "auto_cost": sum(r["cost"] for r in auto)},
    }
