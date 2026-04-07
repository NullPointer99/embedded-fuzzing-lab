def validate_parsed_command(parsed: dict) -> bool:
    """
    Validate the parsed command dictionary according to simple device rules.
    """
    if not isinstance(parsed, dict):
        return False

    cmd = parsed.get("command")
    value = parsed.get("value")

    if cmd == "RESET":
        return value is None

    if cmd == "SET_TEMP":
        if value is None:
            return False
        try:
            temp = int(value)
            return 0 <= temp <= 100
        except ValueError:
            return False

    if cmd == "SET_MODE":
        return value in {"AUTO", "SAFE", "MANUAL"}

    if cmd == "PIN":
        return value is not None and value.isdigit() and len(value) == 4

    if cmd == "UPLOAD":
        if value is None:
            return False

        parts = value.split(";")
        data = {}

        for part in parts:
            if "=" not in part:
                return False
            key, val = part.split("=", 1)
            data[key.strip()] = val.strip()

        if "file" not in data or "size" not in data:
            return False

        if not data["file"]:
            return False

        try:
            size = int(data["size"])
            return 1 <= size <= 10_000_000
        except ValueError:
            return False

    return False