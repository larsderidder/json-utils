from dataclasses import dataclass
from datetime import datetime
import json

from json_utils import EnhancedJSONDecoder, EnhancedJSONEncoder, json_dumps, json_loads


@dataclass
class Item:
    name: str


def test_encoder_handles_dataclass():
    payload = Item(name="demo")
    encoded = json.dumps(payload, cls=EnhancedJSONEncoder)
    assert "demo" in encoded


def test_decoder_handles_datetime():
    raw = {"when": "2024-01-01T12:00:00"}
    decoded = json.loads(json.dumps(raw), cls=EnhancedJSONDecoder)
    assert isinstance(decoded["when"], datetime)


def test_json_helpers():
    payload = {"when": "2024-01-01T12:00:00"}
    decoded = json_loads(json_dumps(payload))
    assert isinstance(decoded["when"], datetime)
