# json-utils

JSON helpers for dataclasses and ISO8601 datetimes.

## Install

Install from source:

```bash
git clone https://github.com/larsderidder/json-utils.git
cd json-utils
python -m venv .venv
. .venv/bin/activate
python -m pip install -U pip
python -m pip install .
```

## Usage

```python
import json
from json_utils import EnhancedJSONEncoder, EnhancedJSONDecoder, json_dumps, json_loads

payload = {"when": "2024-01-01T12:00:00"}
obj = json.loads(json.dumps(payload), cls=EnhancedJSONDecoder)
text = json.dumps(obj, cls=EnhancedJSONEncoder)
decoded = json_loads(json_dumps(payload))
```

## Development

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -U pip
python -m pip install -e ".[dev]"
pytest
```
