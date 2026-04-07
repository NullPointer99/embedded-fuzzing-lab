from hypothesis import given, strategies as st
from python_parser.parser import parse_command
from python_parser.validator import validate_parsed_command


@given(st.text())
def test_parse_command_never_crashes_uncontrollably(text):
    try:
        result = parse_command(text)
        assert isinstance(result, dict)
    except (ValueError, TypeError):
        assert True


@given(st.integers(min_value=-1000, max_value=1000))
def test_set_temp_validation_property(value):
    parsed = {"command": "SET_TEMP", "value": str(value)}
    result = validate_parsed_command(parsed)

    if 0 <= value <= 100:
        assert result is True
    else:
        assert result is False


@given(st.text())
def test_pin_validation_matches_rule(text):
    parsed = {"command": "PIN", "value": text}
    result = validate_parsed_command(parsed)

    expected = text.isdigit() and len(text) == 4
    assert result == expected


@given(st.sampled_from(["AUTO", "SAFE", "MANUAL", "ROOT", "DEBUG", ""]))
def test_mode_validation_expected_behavior(mode):
    parsed = {"command": "SET_MODE", "value": mode}
    result = validate_parsed_command(parsed)

    if mode in {"AUTO", "SAFE", "MANUAL"}:
        assert result is True
    else:
        assert result is False