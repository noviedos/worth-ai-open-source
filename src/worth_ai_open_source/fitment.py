"""Conservative comparison of a requested vehicle with documented applications.

This module does not establish physical compatibility. It only compares literal,
normalized identifiers and requires documented evidence for candidate results.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable


def normalize_identifier(value: str) -> str:
    """Case-fold and remove whitespace/punctuation; do not expand aliases."""
    if not isinstance(value, str):
        raise TypeError("identifier must be a string")
    return re.sub(r"[^a-z0-9]", "", value.casefold())


@dataclass(frozen=True)
class Vehicle:
    year: int
    make: str
    model: str

    @classmethod
    def from_mapping(cls, value: dict[str, Any]) -> "Vehicle":
        year = value.get("year")
        if isinstance(year, bool) or not isinstance(year, int) or not 1885 <= year <= 2100:
            raise ValueError("vehicle year must be an integer from 1885 to 2100")
        make, model = value.get("make"), value.get("model")
        if not isinstance(make, str) or not make.strip() or not isinstance(model, str) or not model.strip():
            raise ValueError("vehicle make and model must be non-empty strings")
        return cls(year, make.strip(), model.strip())


def _has_evidence(record: dict[str, Any]) -> bool:
    evidence = record.get("evidence")
    return isinstance(evidence, list) and any(
        isinstance(item, dict)
        and all(isinstance(item.get(key), str) and item[key].strip()
                for key in ("source", "reference", "retrieved_on"))
        for item in evidence
    )


def load_records(path: str | Path) -> list[dict[str, Any]]:
    """Load and minimally validate a JSON array of part application records."""
    with Path(path).open(encoding="utf-8") as stream:
        records = json.load(stream)
    if not isinstance(records, list):
        raise ValueError("dataset must be a JSON array")
    for index, record in enumerate(records):
        if not isinstance(record, dict) or not isinstance(record.get("part_number"), str):
            raise ValueError(f"record {index} must include a string part_number")
        Vehicle.from_mapping(record.get("vehicle", {}))
        if record.get("claim_status") not in {"manufacturer_listed", "supplier_listed", "unverified"}:
            raise ValueError(f"record {index} has an unsupported claim_status")
        if not isinstance(record.get("evidence"), list):
            raise ValueError(f"record {index} evidence must be an array")
    return records


def compare_vehicle(records: Iterable[dict[str, Any]], requested: Vehicle | dict[str, Any]) -> list[dict[str, Any]]:
    """Return exact literal candidates and explicit review states.

    A candidate requires exact year, make and model after punctuation/case
    normalization and at least one minimally complete evidence reference.
    """
    target = requested if isinstance(requested, Vehicle) else Vehicle.from_mapping(requested)
    results = []
    for record in records:
        vehicle = Vehicle.from_mapping(record["vehicle"])
        same = (vehicle.year == target.year and
                normalize_identifier(vehicle.make) == normalize_identifier(target.make) and
                normalize_identifier(vehicle.model) == normalize_identifier(target.model))
        has_evidence = _has_evidence(record)
        if same and has_evidence and record.get("claim_status") != "unverified":
            status, reason = "exact_candidate", "Exact normalized application with a recorded evidence reference; human verification required."
        elif same:
            status, reason = "needs_review", "Application is unverified or lacks a complete evidence reference."
        else:
            status, reason = "no_match", "No exact year, make, and model application. No aliases or ranges are inferred."
        results.append({"part_number": record["part_number"], "status": status, "reason": reason})
    return results
