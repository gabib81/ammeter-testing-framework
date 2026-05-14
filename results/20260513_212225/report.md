# Ammeter Test Report

## Run Metadata

- Created at: 2026-05-13T21:22:25.585268
- Measurements count: 5
- Sampling frequency Hz: 1

## Summary

| Ammeter | Samples | Success Rate | Mean | Median | Std Dev | Min | Max | Range | Coefficient of Variation |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Greenlee | 5/5 | 100.00% | 0.172539 | 0.126209 | 0.121450 | 0.086755 | 0.386974 | 0.300220 | 0.703900 |

## Reliability Assessment

Reliability is ranked by highest success rate first, then by lowest coefficient of variation. Lower coefficient of variation indicates more stable measurements relative to the mean current.

No ground-truth reference current is provided by the emulator environment, therefore this assessment measures relative precision and consistency rather than absolute accuracy.

| Rank | Ammeter | Success Rate | Std Dev | Coefficient of Variation |
|---:|---|---:|---:|---:|
| 1 | CIRCUTOR | 100.00% | 0.009867 | 0.464098 |
| 2 | ENTES | 100.00% | 34.008293 | 0.611429 |
| 3 | Greenlee | 100.00% | 0.121450 | 0.703900 |

Most reliable ammeter based on this run: **CIRCUTOR**
| ENTES | 5/5 | 100.00% | 55.620958 | 79.471357 | 34.008293 | 14.082201 | 81.486163 | 67.403961 | 0.611429 |

## Reliability Assessment

Reliability is ranked by highest success rate first, then by lowest coefficient of variation. Lower coefficient of variation indicates more stable measurements relative to the mean current.

No ground-truth reference current is provided by the emulator environment, therefore this assessment measures relative precision and consistency rather than absolute accuracy.

| Rank | Ammeter | Success Rate | Std Dev | Coefficient of Variation |
|---:|---|---:|---:|---:|
| 1 | CIRCUTOR | 100.00% | 0.009867 | 0.464098 |
| 2 | ENTES | 100.00% | 34.008293 | 0.611429 |
| 3 | Greenlee | 100.00% | 0.121450 | 0.703900 |

Most reliable ammeter based on this run: **CIRCUTOR**
| CIRCUTOR | 5/5 | 100.00% | 0.021262 | 0.026661 | 0.009867 | 0.006516 | 0.030506 | 0.023990 | 0.464098 |

## Reliability Assessment

Reliability is ranked by highest success rate first, then by lowest coefficient of variation. Lower coefficient of variation indicates more stable measurements relative to the mean current.

No ground-truth reference current is provided by the emulator environment, therefore this assessment measures relative precision and consistency rather than absolute accuracy.

| Rank | Ammeter | Success Rate | Std Dev | Coefficient of Variation |
|---:|---|---:|---:|---:|
| 1 | CIRCUTOR | 100.00% | 0.009867 | 0.464098 |
| 2 | ENTES | 100.00% | 34.008293 | 0.611429 |
| 3 | Greenlee | 100.00% | 0.121450 | 0.703900 |

Most reliable ammeter based on this run: **CIRCUTOR**

## Generated Artifacts

- `summary.json` - Full structured test results and metadata.
- `samples.csv` - Raw measurement samples for all ammeters.
- `plots/` - Visualization charts for measurements and comparison.

## Notes

- Statistical calculations include only successful samples.
- Failed samples are counted for reliability reporting.
- Since no ground-truth reference current is provided, this framework evaluates relative precision and consistency rather than absolute accuracy.