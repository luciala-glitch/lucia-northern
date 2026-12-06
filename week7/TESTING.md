# Week 7 checks

Run these from the project folder:

```bash
python -m pip install -r week7/requirements.txt
python -m pytest -q week7/tests
```

The latest run passed all 224 tests. [Test output](reports/test_results.txt)

## Measurements and exports

I checked the report values against the Week 3 calculator and the saved Week 5 predictions. For a simple hand check, I used a vertical tooth with a 100-pixel root. A crest 15 pixels below the CEJ should give 15% PBL. This also made it easier to check values just above and below 15% and 33%.

Exactly 15% and 33% both belong to Stage II. I checked 14.999% and 33.004% too, because rounding them to one decimal would make the displayed value look like it belongs to a different stage. The table, explanation and PDF now keep the extra digits. CSV usually rounds to two decimals, but keeps more near a cutoff. JSON keeps the original values.

I compared CSV and JSON exports for all 19 demo cases and four edge cases. I also checked the text in 12 PDFs for the case ID, PBL values and simulated-edit label. The tests compare saved CSV and JSON files with a fresh export, so changes to the code do not leave the examples out of date.

## Editing and loading cases

I checked that switching from case 5 to case 68 keeps each case's own points. In case 68, selecting T4 updates the close-up and editor together, and saving an edit changes only that tooth. Two saves followed by a removal stay in the history. An edit needs the reviewer, time and method before the report uses it. Discarding edits asks for a second click.

The upload checks include broken JSON, a list instead of a case, null values and fields with the wrong structure. These show a message instead of stopping the app. I also checked loading a complete JSON export back into the app. File contents identify each upload, so two files with the same name and size stay separate.

## Missing points and review flags

A missing apex leaves PBL blank. One missing crest gives only a minimum stage. The checks also cover invalid coordinates, missing images and duplicate tooth IDs.

The review rule flags a tooth when stage support is below 94% or the model reverses the apex direction. A separate warning marks PBL within three percentage points of a cutoff. I kept these separate because being close to a cutoff and having low stage support are different reasons to look at a tooth again.

## Demo results

The 19 images contain 36 teeth. The rule flagged 17 teeth. The original stage matched the reference for 28 teeth, and 34 matched after simulated edits. The edits use reference points, so this shows what happens in the demo. I have not tested these edits with a clinician yet.

[Results by tooth](reports/all_cases_summary.csv) · [Case totals](reports/all_cases_stats.json)
