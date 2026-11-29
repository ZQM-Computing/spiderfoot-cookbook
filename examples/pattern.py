#!/usr/bin/env python3
"""Normalize a SpiderFoot event into type/value/module.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"type":"DOMAIN_NAME","data":"example.test","module":"sfp_dnsresolve"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"event_type": data.get("type", ""), "value": data.get("data", ""), "module": data.get("module", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
