import pytest
from python_parser.parser import parse_command
from python_parser.validator import validate_parsed_command


def test_parse_valid_set_temp():
    parsed = parse_command("SET_TEMP:25")
    assert parsed["command"] == "SET_TEMP"
    assert parsed["value"] == "25"


def test_parse_valid_reset():
    parsed = parse_command("RESET")
    assert parsed["command"] == "RESET"
    assert parsed["value"] is None


def test_parse_unknown_command():
    with pytest.raises(ValueError):
        parse_command("DELETE_ALL:1")


def test_parse_empty_command():
    with pytest.raises(ValueError):
        parse_command("   ")


def test_parse_non_string():
    with pytest.raises(TypeError):
        parse_command(123)


def test_validate_temp_valid():
    parsed = {"command": "SET_TEMP", "value": "30"}
    assert validate_parsed_command(parsed) is True


def test_validate_temp_out_of_range():
    parsed = {"command": "SET_TEMP", "value": "300"}
    assert validate_parsed_command(parsed) is False


def test_validate_mode_valid():
    parsed = {"command": "SET_MODE", "value": "AUTO"}
    assert validate_parsed_command(parsed) is True


def test_validate_mode_invalid():
    parsed = {"command": "SET_MODE", "value": "HACK"}
    assert validate_parsed_command(parsed) is False


def test_validate_pin_valid():
    parsed = {"command": "PIN", "value": "1234"}
    assert validate_parsed_command(parsed) is True


def test_validate_pin_invalid_length():
    parsed = {"command": "PIN", "value": "12"}
    assert validate_parsed_command(parsed) is False


def test_validate_pin_invalid_non_digit():
    parsed = {"command": "PIN", "value": "12ab"}
    assert validate_parsed_command(parsed) is False


def test_validate_reset_valid():
    parsed = {"command": "RESET", "value": None}
    assert validate_parsed_command(parsed) is True


def test_validate_reset_invalid_with_payload():
    parsed = {"command": "RESET", "value": "NOW"}
    assert validate_parsed_command(parsed) is False


def test_validate_upload_valid():
    parsed = {"command": "UPLOAD", "value": "file=firmware.bin;size=1024"}
    assert validate_parsed_command(parsed) is True


def test_validate_upload_missing_size():
    parsed = {"command": "UPLOAD", "value": "file=firmware.bin"}
    assert validate_parsed_command(parsed) is False


def test_validate_upload_invalid_size():
    parsed = {"command": "UPLOAD", "value": "file=firmware.bin;size=abc"}
    assert validate_parsed_command(parsed) is False