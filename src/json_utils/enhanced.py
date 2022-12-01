"""JSON encoder/decoder helpers."""

from __future__ import annotations

import dataclasses
import json
from datetime import datetime


class EnhancedJSONEncoder(json.JSONEncoder):
    def default(self, o):
        if dataclasses.is_dataclass(o):
            return dataclasses.asdict(o)
        if isinstance(o, datetime):
            return o.isoformat()
        return super().default(o)


def _parse_iso_datetime(value: str) -> datetime | None:
    """Parse an ISO datetime string or return None."""
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


class EnhancedJSONDecoder(json.JSONDecoder):
    def __init__(self, *args, **kwargs):
        super().__init__(object_hook=self.object_hook, *args, **kwargs)

    def object_hook(self, payload):
        for key, value in payload.items():
            if not isinstance(value, str):
                continue
            parsed = _parse_iso_datetime(value)
            if parsed is not None:
                payload[key] = parsed
        return payload


def json_dumps(value, **kwargs) -> str:
    """Dump JSON using EnhancedJSONEncoder by default."""
    return json.dumps(value, cls=EnhancedJSONEncoder, **kwargs)


def json_loads(value: str, **kwargs):
    """Load JSON using EnhancedJSONDecoder by default."""
    return json.loads(value, cls=EnhancedJSONDecoder, **kwargs)
