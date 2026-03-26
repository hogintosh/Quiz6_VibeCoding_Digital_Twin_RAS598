# task.md

## Project
Build a Python command-line tool that analyzes robotics experiment data stored in a CSV file.

## Goal
Create a small but useful CLI utility that reads timestamped sensor data from a CSV file and reports:
- row count
- per-column mean
- minimum and maximum values
- standard deviation
- threshold violations

## Detailed Coding Tasks
1. Create the project structure:
   - `main.py`
   - `sensor_analyzer.py`
   - `tests/test_sensor_analyzer.py`
   - `sample_data.csv`
   - `README.md`

2. Implement CSV loading:
   - Read a CSV file with headers
   - Convert numeric columns to floats
   - Ignore the `timestamp` column during numeric analysis
   - Raise a clear error if the file is missing
   - Raise a clear error if no numeric sensor columns are present

3. Implement statistics:
   - Count total rows
   - Compute mean for each numeric column
   - Compute min and max for each numeric column
   - Compute standard deviation for each numeric column

4. Implement threshold validation:
   - Allow the user to pass a threshold flag such as `--threshold temperature=30`
   - Report whether any values exceeded the threshold
   - Support multiple threshold flags

5. Implement CLI behavior:
   - Accept a CSV path argument
   - Print a readable summary to the terminal
   - Display threshold results clearly

6. Implement tests:
   - Test CSV loading
   - Test statistics generation
   - Test threshold detection
   - Test invalid file handling
   - Test handling of missing numeric columns

7. Documentation:
   - Add setup and run instructions in `README.md`

## Tests and Validations
- Run automated unit tests with `python3 -m unittest discover -s tests`
- Run the CLI manually against `sample_data.csv`
- Verify that threshold violations are reported correctly
- Verify that invalid input produces a clear error message

## Passing Criteria
- The CLI runs without crashing on valid input
- All unit tests pass
- Statistics match the CSV data
- Threshold checks work correctly
- README instructions are accurate
