from python_parser.parser import parse_command
from python_parser.validator import validate_parsed_command


def main():
    while True:
        user_input = input("Enter command (or 'quit'): ").strip()

        if user_input.lower() == "quit":
            break

        try:
            parsed = parse_command(user_input)
            is_valid = validate_parsed_command(parsed)

            print("Parsed:", parsed)
            print("Valid:", is_valid)
        except Exception as exc:
            print("Error:", exc)


if __name__ == "__main__":
    main()