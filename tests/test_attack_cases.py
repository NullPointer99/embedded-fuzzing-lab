import pytest
from python_parser.parser import parse_command
from python_parser.validator import validate_parsed_command


@pytest.mark.parametrize("command_text", [
    "",
    "   ",
    "A" * 300,
    "SET_TEMP:-999",
    "SET_TEMP:999999999",
    "SET_TEMP:25:EXTRA",
    "SET_MODE:HACK",
    "PIN:12",
    "PIN:abcd",
    "PIN:!!!!",
    "RESET:NOW",
    "UPLOAD:file=firmware.bin",
    "UPLOAD:size=1024",
    "UPLOAD:file=;size=1024",
    "UPLOAD:file=firmware.bin;size=-5",
    "'; DROP TABLE devices; --",
    "../../etc/passwd",
    "🔥🔥🔥",
])
def test_parser_handles_attack_like_inputs(command_text):
    try:
        parsed = parse_command(command_text)
        assert isinstance(parsed, dict)
    except (ValueError, TypeError):
        assert True


@pytest.mark.parametrize("command_text,expected_valid", [
    ("SET_TEMP:25", True),
    ("SET_TEMP:-1", False),
    ("SET_TEMP:101", False),
    ("SET_MODE:AUTO", True),
    ("SET_MODE:ROOT", False),
    ("PIN:1234", True),
    ("PIN:99999", False),
    ("RESET", True),
    ("UPLOAD:file=firmware.bin;size=2048", True),
    ("UPLOAD:file=firmware.bin", False),
])
def test_validation_of_attack_related_cases(command_text, expected_valid):
    try:
        parsed = parse_command(command_text)
        assert validate_parsed_command(parsed) == expected_valid
    except (ValueError, TypeError):
        assert expected_valid is False