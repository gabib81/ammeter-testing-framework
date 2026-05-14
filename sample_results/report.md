# Ammeter Test Report

## Run Metadata

- Created at: 2026-05-14T11:43:35.275110
- Configured measurements count: 5
- Total duration seconds: 5
- Sampling frequency Hz: 1

## Summary

| Ammeter | Samples | Success Rate | Mean | Median | Std Dev | Min | Max | Range | Coefficient of Variation |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Greenlee | 5/5 | 100.00% | 0.373802 | 0.360982 | 0.321434 | 0.010502 | 0.843015 | 0.832513 | 0.859906 |
| ENTES | 5/5 | 100.00% | 57.247694 | 49.102849 | 23.369627 | 37.374545 | 97.679418 | 60.304873 | 0.408220 |
| CIRCUTOR | 5/5 | 100.00% | 0.035705 | 0.043958 | 0.017412 | 0.010417 | 0.049944 | 0.039526 | 0.487661 |

## Reliability Assessment

Reliability is ranked by highest success rate first, then by lowest coefficient of variation. Lower coefficient of variation indicates more stable measurements relative to the mean current.

No ground-truth reference current is provided by the emulator environment, therefore this assessment measures relative precision and consistency rather than absolute accuracy.

| Rank | Ammeter | Success Rate | Std Dev | Coefficient of Variation |
|---:|---|---:|---:|---:|
| 1 | ENTES | 100.00% | 23.369627 | 0.408220 |
| 2 | CIRCUTOR | 100.00% | 0.017412 | 0.487661 |
| 3 | Greenlee | 100.00% | 0.321434 | 0.859906 |

Most reliable ammeter based on this run: **ENTES**

## Generated Artifacts

- `summary.json` - Full structured test results and metadata.
- `samples.csv` - Raw measurement samples for all ammeters.
- `plots/` - Visualization charts for measurements and comparison.

## Notes

- Statistical calculations include only successful samples.
- Failed samples are counted for reliability reporting.
- Since no ground-truth reference current is provided, this framework evaluates relative precision and consistency rather than absolute accuracy.