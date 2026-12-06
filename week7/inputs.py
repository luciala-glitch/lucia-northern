"""Read a case JSON before handing it to the reporting app."""

from __future__ import annotations

import json
import math
from typing import Any


def load_case_json(raw: bytes) -> dict[str, Any]:
    try:
        payload = json.loads(raw)
    except (ValueError, UnicodeError) as exc:
        raise ValueError("This file is not valid JSON. Choose a case JSON or a complete Week 7 JSON export.") from exc
    if not isinstance(payload, dict):
        raise ValueError("The JSON must contain a case object, not a list or a single value.")
    case = payload.get("input_case", payload)
    if not isinstance(case, dict):
        raise ValueError("input_case must contain a case object.")
    if "report_version" in payload and "input_case" not in payload:
        raise ValueError("This report has no input_case. Download JSON (complete case) from the app to resume editing.")
    if not isinstance(case.get("teeth"), list):
        raise ValueError("The case needs a teeth list. It can be empty if no teeth have been measured.")

    def object_or_none(value: Any, field: str) -> None:
        if value is not None and not isinstance(value, dict):
            raise ValueError(f"{field} must be an object or null.")

    def text_or_none(value: Any, field: str) -> None:
        if value is not None and not isinstance(value, str):
            raise ValueError(f"{field} must be text or null.")

    def finite(value: Any) -> bool:
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            return False
        try:
            return math.isfinite(value)
        except OverflowError:
            return False

    text_or_none(case.get("case_id"), "case_id")
    object_or_none(case.get("image"), "image")
    image = case.get("image") or {}
    text_or_none(image.get("path"), "image.path")
    for i, tooth in enumerate(case["teeth"], 1):
        label = f"Tooth row {i}"
        if not isinstance(tooth, dict):
            raise ValueError(f"{label} must be an object.")
        for field in ("label", "arch", "site"):
            text_or_none(tooth.get(field), f"{label}: {field}")
        if tooth.get("tooth_id") is not None and not isinstance(tooth["tooth_id"], (str, int)):
            raise ValueError(f"{label}: tooth_id must be a number or text.")
        bbox = tooth.get("bbox")
        if bbox is not None and (not isinstance(bbox, list) or len(bbox) != 4 or not all(finite(v) for v in bbox)):
            raise ValueError(f"{label}: bbox needs four finite pixel coordinates.")
        records = []
        for field in ("auto", "manual"):
            record = tooth.get(field)
            object_or_none(record, f"{label}: {field}")
            if record is not None:
                records.append(record)
        history = tooth.get("correction_history")
        if history is not None:
            if not isinstance(history, list) or any(not isinstance(e, dict) for e in history):
                raise ValueError(f"{label}: correction_history must be a list of edit records.")
            if any(e.get("action", "save") not in ("save", "remove") for e in history):
                raise ValueError(f"{label}: history actions must be save or remove.")
            records.extend(history)
        for record in records:
            for field in ("landmarks", "sigma_px", "stage_probabilities"):
                object_or_none(record.get(field), f"{label}: {field}")
            for field in ("reviewer_id", "saved_at_utc", "method", "note"):
                text_or_none(record.get(field), f"{label}: {field}")
            for field in ("sigma_px", "stage_probabilities"):
                if any(not finite(v) or v < 0 for v in (record.get(field) or {}).values()):
                    raise ValueError(f"{label}: {field} needs finite, nonnegative numbers.")
            if any(v > 1 for v in (record.get("stage_probabilities") or {}).values()):
                raise ValueError(f"{label}: stage probabilities must be between zero and one.")
            ci = record.get("pbl_ci95")
            if ci is not None and (not isinstance(ci, list) or len(ci) != 2
                                   or not all(finite(v) for v in ci) or ci[0] > ci[1]):
                raise ValueError(f"{label}: pbl_ci95 needs two ordered, finite numbers.")
    return case
