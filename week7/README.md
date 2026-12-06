# Week 7 · Reviewing periodontal bone loss on a radiograph

In Week 5 I saved the landmarks for each tooth. This week I used those points to make a report. I wanted to see how moving a point changed the periodontal bone loss (PBL) measurement.

On a Mac, double-click `Open-Week7.command` inside the week7 folder to open the editor. Keep the terminal window open during the demo. You can also use the commands below.

The [case browser](case-review.html) shows saved results. Download the repository and open this HTML file locally; GitHub displays its source code. In the editor you can select a tooth, enter your name under **Reviewer name or ID**, edit its points and export the updated report.

## Try one case

From the project folder, run the following commands.

```bash
python -m pip install -r week7/requirements.txt
python -m streamlit run week7/app.py
```

Choose **DENPAR-TEST-68**, leave simulated corrections on, and select **T4**. The original prediction gives 31.2% PBL (Stage II). After two landmarks move, the distal surface gives 35.0% (Stage III/IV). The close-up shows which points moved. The history below it records where the correction came from.

The PDF includes the annotated image, tooth table and warnings. The CSV has one row per tooth. The JSON includes the input coordinates and correction history. Edits last for the current session, so download the JSON to keep them. To continue later, choose **Upload case JSON** and select that export. The JSON keeps the points and history; it does not embed the X-ray, so keep the image at its saved path. [Example PDF](reports/cases/DENPAR-TEST-68/DENPAR-TEST-68.pdf) · [Demo walkthrough](DEMO.md)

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

Open `auto` for the original prediction or `manual` for the latest edit. The list in `correction_history` shows each save and removal. Check `final.source` to see which measurement the report used. A correction missing its reviewer, time or method stays in the record and raises a warning. The table falls back to the automated measurement if available.

These are tooth-level research measurements on a 2D image. Projection and overlap can affect the result. The report does not establish a patient diagnosis or distinguish Stage III from Stage IV.

## Checks

The [test notes](TESTING.md) cover the export comparisons and hand calculations. The [edge cases](reports/edge_cases/) include a missing apex, one missing crest, an invalid correction, and a case with neither an ID nor an image. I checked that edits stay with the right case. I also checked that saving twice keeps both edits in the history.

```bash
python -m pytest -q week7/tests
python -m week7.build_reports
```

Rebuilding uses the images in `week4/demo_denpar/external_test/` and the saved predictions in `week5/reports/`. The generated files go into [reports](reports/). The JSON fields are defined in the [report schema](case_report.schema.json).

## Common warnings

Missing points can leave a tooth unmeasurable or give only a minimum stage. Values near 15% or 33% get a boundary warning. Corrections that change the stage are marked separately. The [warning reference](WARNINGS.md) lists all codes.

## Editing coordinates

The editor uses pixels in the original image: x increases to the right and y increases downward. Resizing the preview does not change those coordinates. Select a tooth first, then edit its named landmarks. Direct dragging on the image is not implemented yet.
