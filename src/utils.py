# src/utils.py

def get_int_input(prompt, error_msg="Invalid input! Please enter a valid number."):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print(error_msg)


def get_non_empty_string(prompt, error_msg="Field cannot be empty!"):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(error_msg)


def get_confirm_prompt(prompt):
    return input(f"{prompt} (y/n): ").strip().lower() == "y"