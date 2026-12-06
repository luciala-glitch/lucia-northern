# Report warnings

| Code | Level | When |
|---|---|---|
| `MISSING_LANDMARKS` | high | a point needed for the long axis is missing; no PBL |
| `SINGLE_SURFACE_ONLY` | high | one crest is missing; no stage, only "at least Stage X" |
| `INVALID_GEOMETRY` | high | the calculator rejected the points, e.g. crest above the CEJ |
| `CORRECTION_INVALID` | high | the correction cannot be measured; nothing is reported |
| `CORRECTION_PROVENANCE_MISSING` | high | the correction has no reviewer, time or method; it is not used |
| `FLAGGED_NOT_REVIEWED` | high | flagged by the Week 5 rule but not corrected yet |
| `LOW_STAGE_SUPPORT` | medium | the AI stage has less than 94% support (Week 5 rule) |
| `NEAR_STAGE_BOUNDARY` | medium | the reported PBL is within 3 pp of 15% or 33% |
| `ORIENTATION_SWITCHED` | medium | the orientation check reversed the apex direction |
| `STAGE_CHANGED_BY_CORRECTION` | medium | the AI stage and corrected stage are different |
| `INTERVAL_SPANS_BOUNDARY` | info | the AI 95% interval crosses 15% or 33% |
| `WIDE_INTERVAL` | info | the AI 95% interval is wider than 20 pp |
| `CORRECTION_OUTSIDE_AI_95` | info | a point was moved outside the AI 95% circle |
| `CORRECTION_ADDED_OR_REMOVED` | info | the correction added or removed a point |
| `MANUAL_NO_MODEL_UNCERTAINTY` | info | corrected values have no model interval |
| `MISSING_CASE_ID`, `NO_IMAGE`, `IMAGE_NOT_FOUND`, `NO_TEETH`, `DUPLICATE_TOOTH_ID` | case | incomplete case data |

The interval crossed a stage cutoff for 27 of the 36 teeth. I moved this warning to info so the other warnings are easier to find.
