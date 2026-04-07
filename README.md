# Embedded Fuzzing Lab

## Overview
This project explores input validation, logical attack simulation, and fuzz-style testing for a small embedded-style command parser.

The project was created as a beginner-friendly software security exercise with relevance to:
- fuzzing
- robustness testing
- logical attack simulation
- Python and C-based input handling
- documentation of findings

## Project Structure

- `python_parser/` - Python parser and validator
- `c_parser/` - small C parser implementation
- `tests/` - unit tests, attack-style tests, property-based tests, findings
- `tool_evaluation/` - comparison of fuzzing/testing approaches
- `docs/` - security assessment concept and AI tool notes

## Supported Commands

Examples:
- `SET_TEMP:25`
- `SET_MODE:AUTO`
- `PIN:1234`
- `RESET`
- `UPLOAD:file=firmware.bin;size=1024`

## Setup

### 1. Create and activate virtual environment
Windows:
```bash
python -m venv venv
venv\Scripts\activate