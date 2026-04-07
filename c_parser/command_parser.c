#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>

int is_digits(const char *s) {
    for (int i = 0; s[i] != '\0'; i++) {
        if (!isdigit((unsigned char)s[i])) {
            return 0;
        }
    }
    return 1;
}

int main(int argc, char *argv[]) {
    if (argc != 2) {
        printf("Usage: %s <command>\n", argv[0]);
        return 1;
    }

    char *input = argv[1];

    if (strlen(input) == 0) {
        printf("Empty command\n");
        return 1;
    }

    if (strlen(input) > 256) {
        printf("Command too long\n");
        return 1;
    }

    if (strcmp(input, "RESET") == 0) {
        printf("Valid RESET command\n");
        return 0;
    }

    if (strncmp(input, "PIN:", 4) == 0) {
        char *pin = input + 4;

        if (strlen(pin) != 4) {
            printf("Invalid PIN length\n");
            return 1;
        }

        if (!is_digits(pin)) {
            printf("PIN must contain only digits\n");
            return 1;
        }

        printf("Valid PIN command\n");
        return 0;
    }

    if (strncmp(input, "SET_TEMP:", 9) == 0) {
        char *temp_str = input + 9;

        if (!is_digits(temp_str)) {
            printf("Temperature must be numeric\n");
            return 1;
        }

        int temp = atoi(temp_str);

        if (temp < 0 || temp > 100) {
            printf("Temperature out of range\n");
            return 1;
        }

        printf("Valid SET_TEMP command\n");
        return 0;
    }

    printf("Unknown command\n");
    return 1;
}