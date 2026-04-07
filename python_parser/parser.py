def parse_command(command: str) -> dict:
    """
    Parse a device-style command string into a structured dictionary.

    Supported examples:
    - SET_TEMP:25
    - SET_MODE:AUTO
    - PIN:1234
    - RESET
    - UPLOAD:file=firmware.bin;size=1024
    """
    if not isinstance(command, str):
        raise TypeError("command must be a string")

    command = command.strip()

    if not command:
        raise ValueError("command cannot be empty")

    if len(command) > 256:
        raise ValueError("command too long")

    if ":" in command:
        cmd, value = command.split(":", 1)
        cmd = cmd.strip().upper()
        value = value.strip()
    else:
        cmd = command.strip().upper()
        value = None

    allowed_commands = {"SET_TEMP", "SET_MODE", "PIN", "RESET", "UPLOAD"}

    if cmd not in allowed_commands:
        raise ValueError(f"unknown command: {cmd}")

    return {
        "command": cmd,
        "value": value
    }