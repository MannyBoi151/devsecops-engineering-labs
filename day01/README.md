# Day 01 - Python Fundamentals

## Project: CVSS Severity Classifier

A Python command-line application that classifies vulnerability
severity based on a user-provided CVSS score.

## Learning Objectives

- Variables and data types
- User input and type conversion
- Comparison and logical operators
- Conditional statements
- Input validation
- Specific exception handling

## Usage

```bash
python3 cvss_classifier.py
```

## Example

Input: 9.8

Output: Critical

## Dependencies

Python 3. No external dependencies required.

## Known Limitations

- Processes one vulnerability score per execution.
- Does not ingest vulnerability reports.
- Does not enforce CVSS decimal precision.
- Does not explicitly reject NaN values.

## Lessons Learned

- Conditional statements are evaluated sequentially.
- Independent if statements can produce multiple outputs.
- Specific exception handling prevents unexpected errors
  from being incorrectly reported as invalid user input.
