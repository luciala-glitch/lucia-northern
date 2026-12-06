# Week 7 · Reviewing periodontal bone loss on a radiograph

This week I turned the saved Week 5 measurements into a case report. I put the X-ray, PBL values, stages and warnings together so they are easier to review. I also kept the original prediction next to the edited result to show what changed when a point moved.

On a Mac, double-click `Open-Week7.command` inside the week7 folder to open the editor. Keep the terminal window open during the demo. You can also use the commands below.

The [case browser](case-review.html) is a quick way to look through the saved cases. Download the repo and open that file on your computer. Clicking it on GitHub shows the HTML code. In the editor you can select a tooth, enter your name under **Reviewer name or ID**, edit its points and export the updated report.

## Try one case

From the project folder, run the following commands.

```bash
python -m pip install -r week7/requirements.txt
python -m streamlit run week7/app.py
```

Choose **DENPAR-TEST-68**, leave simulated corrections on, and select **T4**. The original prediction gives 31.2% PBL (Stage II). After two landmarks move, the distal surface gives 35.0% (Stage III/IV). The close-up shows which points moved. The history below it records where the correction came from.

There are three download options: PDF for the image and results, CSV for the tooth table, and JSON for the points and edit history. Download the JSON before closing the app if you want to keep your edits. You can load it again under **Upload case JSON**. Keep the X-ray in the same location too, since the JSON only saves its file path. [Example PDF](reports/cases/DENPAR-TEST-68/DENPAR-TEST-68.pdf) · [Demo walkthrough](DEMO.md)

## What I found

| DenPAR test set | Result |
|---|---|
| Radiographs and teeth | 19 images, 36 teeth |
| Teeth flagged for review | 17 |
| Automated stages matching the reference | 28 of 36 |
| Stages matching after simulated corrections | 34 of 36 |

I used the DenPAR reference points to simulate edits. For each flagged tooth, I replaced the two points with the most uncertainty. Then I checked the table and the three exports. Because the edits use the reference itself, I expect more stages to match after an edit. I still need edits from a clinician to see how this works in practice.

The review rule missed **DENPAR-TEST-100, T1**. The model gave it 43.5% PBL with 99% stage support, but the reference was 13.6%. **DENPAR-TEST-22, T2** shows a different problem. Even after correction, 14.9% falls just below the Stage II cutoff.

## How to read a tooth record

The [report code](report.py) uses the Week 3 calculator for the mesial and distal surfaces. The larger PBL sets the tooth stage. Values below 15% fall in Stage I, 15% through 33% in Stage II, and values above 33% in Stage III/IV. If one crest is missing, the measurable side gives only a minimum stage.

In the JSON, `auto` holds the original prediction and `manual` holds the latest edit. `correction_history` keeps earlier saves and removals, and `final.source` shows which result is in the report. An edit needs a reviewer, time and method. If those are missing, the edit stays in the history, but the report uses the original prediction when available.

The stages here only use bone loss on this X-ray. Image angle and overlapping teeth can affect the measurements. A dentist would need more information to diagnose a patient or separate Stage III from Stage IV.

## Checks

The [test notes](TESTING.md) cover the export comparisons and hand calculations. The [edge cases](reports/edge_cases/) include a missing apex, one missing crest, an invalid correction, and a case with neither an ID nor an image. I checked that edits stay with the right case. I also checked that saving twice keeps both edits in the history.

```bash
python -m pytest -q week7/tests
python -m week7.build_reports
```

To rebuild the saved reports, the code reads the images in `week4/demo_denpar/external_test/` and the saved predictions in `week5/reports/`. It saves the new files in [reports](reports/). The JSON fields are defined in the [report schema](case_report.schema.json).

## Small fixes after checking the app

A bad JSON file could stop the app, so I added a message that explains what is wrong with the file. I also fixed the rounding near the stage cutoffs. For example, 14.99% should not show up as 15.0% next to Stage I. The table and exported reports now keep more decimal places when needed.

## Common warnings

Missing points can leave a tooth unmeasurable or give only a minimum stage. Values near 15% or 33% get a boundary warning. Corrections that change the stage are marked separately. The [warning reference](WARNINGS.md) lists all codes.

## Editing coordinates

Choose a tooth before editing its points. The coordinates refer to the original X-ray: x goes right and y goes down. Making the preview larger does not change those numbers. For now, edits use the number fields; I have not added dragging on the image.
