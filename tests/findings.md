# Findings from Fuzzing and Input Validation Testing

## Overview
This project evaluated how a simple device-style command parser handled valid, malformed, and adversarial inputs using unit tests, attack-style cases, and property-based testing with Hypothesis.

## Finding 1: Overly long command strings
- Example input: `"A" * 300`
- Observation: long inputs should be rejected early
- Risk: very long inputs can stress parsers and may cause undefined behavior in lower-level systems
- Action taken: added a maximum command length check in both Python and C versions

## Finding 2: RESET command with payload
- Example input: `RESET:NOW`
- Observation: parser structure allowed splitting the command, but validator rejected it
- Risk: logical misuse of command semantics
- Action taken: documented as an invalid command case and covered with tests

## Finding 3: Invalid PIN formats
- Example inputs: `PIN:12`, `PIN:abcd`, `PIN:!!!!`
- Observation: validator correctly rejected malformed PIN values
- Risk: weak authentication handling if such inputs were accepted
- Action taken: retained digit-only and fixed-length validation

## Finding 4: Out-of-range temperature values
- Example inputs: `SET_TEMP:-999`, `SET_TEMP:999999999`
- Observation: validation rejected values outside the allowed range
- Risk: invalid device configuration or unstable behavior
- Action taken: range checks kept in both implementations

## Finding 5: Incomplete upload metadata
- Example inputs:
  - `UPLOAD:file=firmware.bin`
  - `UPLOAD:size=1024`
- Observation: upload command required both file and size fields
- Risk: incomplete parsing of update metadata
- Action taken: strict field presence validation added

## Learning Outcome
The project showed that even simple command-based interfaces need explicit validation for:
- type
- format
- range
- required fields
- length
- command semantics

Property-based testing helped confirm that the parser handled a broad range of unexpected inputs without uncontrolled crashes.