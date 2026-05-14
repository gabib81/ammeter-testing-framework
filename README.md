# Ammeter Testing Framework

## Overview

This project implements a comprehensive testing framework for current measurement systems using multiple ammeter emulators.

The framework supports three ammeter types:

- Greenlee
- ENTES
- CIRCUTOR

The solution provides a unified testing interface, configurable sampling, statistical analysis, result archiving, visualization, and relative reliability assessment between ammeter types.

---

## Main Capabilities

- Starts multiple ammeter emulators
- Sends valid measurement commands to each ammeter
- Uses a configuration-driven execution model
- Collects multiple current samples from each ammeter
- Calculates statistical metrics
- Archives test results into JSON, CSV, and Markdown files
- Generates visualization charts
- Compares ammeters by relative reliability and stability
- Handles communication and measurement failures without stopping the full test run

---

## Project Structure

```text
Ammeters/
  Greenlee_Ammeter.py
  Entes_Ammeter.py
  Circutor_Ammeter.py
  base_ammeter.py
  client.py

config/
  config.yaml

src/
  analysis/
    result_analyzer.py
    reliability_assessor.py

  reporting/
    report_writer.py
    visualizer.py

  testing/
    test_framework.py

  utils/
    config.py

results/
  <run_id>/
    summary.json
    samples.csv
    report.md
    plots/
      greenlee_measurements.png
      entes_measurements.png
      circutor_measurements.png
      greenlee_distribution.png
      entes_distribution.png
      circutor_distribution.png
      comparison_mean_current.png
      comparison_standard_deviation.png
```

---

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

The implemented solution uses the following external libraries:

- PyYAML
- matplotlib

Other libraries listed in `requirements.txt` were included in the original project package and may be used for future extensions.

---

## Configuration

The framework is configured through:

```text
config/config.yaml
```

Example configuration:

```yaml
ammeters:
  greenlee:
    name: "Greenlee"
    port: 5001
    command: "MEASURE_GREENLEE -get_measurement"

  entes:
    name: "ENTES"
    port: 5002
    command: "MEASURE_ENTES -get_data"

  circutor:
    name: "CIRCUTOR"
    port: 5003
    command: "MEASURE_CIRCUTOR -get_measurement -current"

testing:
  startup_delay_seconds: 3
  measurements_count: 5
  sampling_frequency_hz: 1

result_management:
  output_dir: "results"
```

The configuration file controls:

- Ammeter names
- Ports
- Measurement commands
- Number of samples
- Sampling frequency
- Output directory

This makes the framework easier to maintain and extend without changing the core code.

---

## How to Run

From the project root directory, run:

```bash
python main.py
```

The script will:

1. Load the configuration file
2. Start all ammeter emulators
3. Run sampling tests for each ammeter
4. Calculate statistical metrics
5. Perform reliability assessment
6. Save result files
7. Generate visualization charts

---

## Output

Each execution creates a unique timestamp-based directory under:

```text
results/
```

Example:

```text
results/
  20260513_205352/
    summary.json
    samples.csv
    report.md
    plots/
      greenlee_measurements.png
      entes_measurements.png
      circutor_measurements.png
      greenlee_distribution.png
      entes_distribution.png
      circutor_distribution.png
      comparison_mean_current.png
      comparison_standard_deviation.png
```

---

## Generated Files

### summary.json

Contains the full structured test execution data, including:

- Metadata
- Configuration
- Raw samples
- Statistical analysis
- Reliability assessment

This file is useful for future automation, historical comparison, and deeper analysis.

---

### samples.csv

Contains all raw measurement samples in tabular format.

Example columns:

```text
ammeter_type,ammeter_name,sample_index,timestamp,value,status
```

This file can be opened in Excel, Google Sheets, or analyzed later using Python tools such as pandas.

---

### report.md

Human-readable report containing:

- Run metadata
- Summary table
- Reliability assessment
- Generated artifacts
- Notes and limitations

This is the main report file intended for quick review.

---

### plots/

Contains generated visualization charts:

- Per-ammeter measurement line charts
- Per-ammeter distribution histograms
- Mean current comparison chart
- Standard deviation comparison chart

Example chart files:

```text
greenlee_measurements.png
entes_measurements.png
circutor_measurements.png
greenlee_distribution.png
entes_distribution.png
circutor_distribution.png
comparison_mean_current.png
comparison_standard_deviation.png
```

---

## Statistical Analysis

For each ammeter, the framework calculates:

- Total samples
- Successful samples
- Failed samples
- Success rate
- Failure rate
- Mean current
- Median current
- Standard deviation
- Minimum current
- Maximum current
- Range
- Coefficient of variation

Only successful samples are included in statistical calculations.

Failed samples are still counted for reliability reporting.

---

## Visualization

The framework generates several chart types for each test run.

### Measurement Line Charts

A line chart is generated for each ammeter.

These charts show the current value for each sample index and help identify measurement changes over time.

Generated files:

```text
greenlee_measurements.png
entes_measurements.png
circutor_measurements.png
```

---

### Distribution Histograms

A histogram is generated for each ammeter.

These charts show the distribution of current measurement values and help understand how spread out the measurements are.

Generated files:

```text
greenlee_distribution.png
entes_distribution.png
circutor_distribution.png
```

---

### Comparison Charts

The framework also generates comparison charts across all ammeters:

```text
comparison_mean_current.png
comparison_standard_deviation.png
```

The mean comparison chart helps compare average current values.

The standard deviation comparison chart helps compare measurement stability.

---

## Reliability Assessment

The framework compares ammeters by relative reliability and stability.

Because the emulator environment does not provide a ground-truth current value, the framework does not claim absolute accuracy.

Instead, it ranks ammeters using:

1. Highest success rate
2. Lowest coefficient of variation

Lower coefficient of variation indicates more stable measurements relative to the mean current.

The reliability assessment is included in:

- Console output
- `summary.json`
- `report.md`

---

## Fixes Applied

The original project contained several issues that prevented full execution and reuse of measurement data.

### Issues Found

1. `main.py` started the emulator servers but did not request measurements because the client calls were commented out.
2. Some measurement commands in the comments did not match the commands expected by the emulator implementations.
3. The original client printed measurement values but did not return them to the caller.
4. Configuration values such as ports and commands were initially hardcoded in the script.
5. The original framework class existed only as a placeholder and did not implement actual sampling or analysis.

---

### Fixes Implemented

- Updated `main.py` to start all emulators and execute the full testing framework
- Used the correct command for each ammeter
- Updated `client.py` to return numeric `float` values
- Added socket timeout and error handling
- Added configuration-driven ports, commands, and sampling settings
- Implemented sampling execution for all configured ammeters
- Added structured statistical analysis
- Added result archiving to JSON, CSV, and Markdown
- Added visualization charts
- Added relative reliability assessment

---

## Design Decisions

### Unified Testing Interface

A dedicated `AmmeterTestFramework` class was added to provide a unified interface for testing all ammeter types.

This allows the same execution flow to be used for Greenlee, ENTES, and CIRCUTOR.

---

### Configuration-Driven Execution

Ports, commands, sampling count, sampling frequency, and output directory are loaded from `config.yaml`.

This reduces hardcoded values and improves maintainability.

For example, changing the number of samples or the port of an ammeter requires only a configuration change.

---

### Separation of Responsibilities

The framework is divided into dedicated components:

- `AmmeterTestFramework` - sampling execution
- `ResultAnalyzer` - statistical analysis
- `ReliabilityAssessor` - reliability ranking
- `ReportWriter` - result archiving
- `ResultVisualizer` - chart generation
- `client.py` - socket communication with ammeter emulators

This structure keeps each component focused and easier to maintain.

---

### Robust Result Management

Every test execution creates a unique timestamp-based results directory.

This makes it possible to keep historical runs and compare results over time.

---

### Failure-Tolerant Sampling

A failed sample does not stop the full test run.

Instead, the sample is marked as failed and included in the result summary.

This is important for test stability, especially when testing communication-based or embedded-style systems.

---

## Error Handling

The client handles common communication issues:

- Socket timeout
- Connection refused
- Empty response
- Invalid numeric response
- General socket errors

When a measurement request fails, the framework stores the sample with:

```text
status = failed
value = None
```

Successful and failed samples are both included in the final reports.

---

## Limitations

- The emulators generate random measurements, so results vary between runs.
- No external reference current is provided, so absolute accuracy cannot be determined.
- Reliability assessment is based on relative stability and success rate.
- The current implementation runs ammeter tests sequentially after all emulators are started.
- The visualization charts are saved as PNG files and are not currently embedded directly inside the Markdown report.

---

## Future Improvements

Possible future improvements:

- Add automated unit tests with pytest
- Add advanced error simulation
- Add historical comparison between test runs
- Add HTML report generation
- Add command-line arguments for config path and sampling settings
- Add parallel sampling execution
- Add configurable chart generation
- Add thresholds for pass/fail quality gates
- Add trend analysis across multiple historical runs

---

## Example Console Summary

Example output after running the framework:

```text
Test execution summary:
-----------------------

Greenlee:
  Samples: 5/5 successful, 0 failed
  Success rate: 100.00%
  Failure rate: 0.00%
  Mean current: 0.217038 A
  Median current: 0.169592 A
  Standard deviation: 0.114118
  Min current: 0.106374 A
  Max current: 0.400000 A
  Range: 0.293626
  Coefficient of variation: 0.525797

Reliability assessment:
-----------------------

Ranking:
  1. CIRCUTOR
  2. Greenlee
  3. ENTES

Most reliable ammeter based on this run: CIRCUTOR
```

---

## Submission Notes

To review the solution:

1. Install dependencies
2. Run `python main.py`
3. Open the latest directory under `results/`
4. Review:
   - `report.md`
   - `summary.json`
   - `samples.csv`
   - `plots/`

The main human-readable output is available in:

```text
results/<run_id>/report.md
```