# Robotics CSV Analyzer

A small Python CLI tool that analyzes robotics experiment data stored in a CSV file.

## Features
- Loads CSV sensor data
- Computes row count, mean, min, max, and standard deviation
- Checks user-specified thresholds
- Includes unit tests

## Expected CSV Format
The file should contain a header row. Example:

```csv
timestamp,temperature,current,vibration
0.0,24.5,0.42,0.01
0.1,24.8,0.45,0.02
```

The `timestamp` column is ignored during numeric analysis.

## Run the Program

```bash
python3 main.py sample_data.csv
```

Example with thresholds:

```bash
python3 main.py sample_data.csv --threshold temperature=30 --threshold current=1.0
```

## Run Tests

```bash
python3 -m unittest discover -s tests
```
