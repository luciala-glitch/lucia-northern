"""Uploaded files should either load as a case or give a readable error."""

import io
import json

import pytest
from streamlit.testing.v1 import AppTest

from week7.cases import build_demo_cases
from week7.export import to_json
from week7.inputs import load_case_json
from week7.report import build_case_report


@pytest.mark.parametrize("raw", [b"{broken", b"[]", b"null", b"42", b"\xff",
                                 b'{"teeth": {}}', b'{"teeth": [null]}',
                                 b'{"teeth": [], "image": "image.jpg"}',
                                 b'{"teeth": [{"auto": {"landmarks": []}}]}',
                                 b'{"teeth": [{"auto": {"pbl_ci95": [20, 10]}}]}'])
def test_bad_upload_shows_error_without_crashing(raw, monkeypatch):
    with pytest.raises(ValueError):
        load_case_json(raw)
    monkeypatch.setattr("streamlit.file_uploader", lambda *args, **kwargs: io.BytesIO(raw))
    at = AppTest.from_file("week7/app.py", default_timeout=120).run()
    at.sidebar.radio[0].set_value("Upload case JSON").run()
    assert not at.exception
    assert len(at.error) == 1
    assert not at.get("download_button")


def test_complete_export_can_resume_editing(monkeypatch):
    case = build_demo_cases()[5]
    raw = to_json(build_case_report(case), case).encode()
    assert load_case_json(raw) == case
    monkeypatch.setattr("streamlit.file_uploader", lambda *args, **kwargs: io.BytesIO(raw))
    at = AppTest.from_file("week7/app.py", default_timeout=120).run()
    at.sidebar.radio[0].set_value("Upload case JSON").run()
    assert not at.exception
    assert any(h.value == f"Case {case['case_id']}" for h in at.subheader)
    assert len(at.get("download_button")) == 3


def test_incomplete_measurements_are_allowed():
    case = {"case_id": "missing-points", "teeth": [{"tooth_id": 1, "auto": {"landmarks": {}}}]}
    loaded = load_case_json(json.dumps(case).encode())
    report = build_case_report(loaded)
    assert report["teeth"][0]["final"]["pbl_max_pct"] is None


def test_empty_case_is_allowed():
    assert load_case_json(b'{"teeth": []}') == {"teeth": []}


@pytest.mark.parametrize("value,shown,stage", [(14.999, "14.999", "I"), (33.004, "33.004", "III/IV")])
def test_uploaded_boundary_value_matches_app_table(value, shown, stage, monkeypatch):
    case = {"case_id": "boundary", "teeth": [{"tooth_id": 1, "auto": {"landmarks": {
        "mesial_cej": [0, 0], "distal_cej": [10, 0], "apex": [5, 100],
        "mesial_bc": [0, value], "distal_bc": [10, 1],
    }}}]}
    raw = json.dumps(case).encode()
    monkeypatch.setattr("streamlit.file_uploader", lambda *args, **kwargs: io.BytesIO(raw))
    at = AppTest.from_file("week7/app.py", default_timeout=120).run()
    at.sidebar.radio[0].set_value("Upload case JSON").run()
    assert not at.exception
    row = at.dataframe[0].value.iloc[0]
    assert row["PBL (worse) %"] == row["AI PBL %"] == shown
    assert row["Stage"] == stage
