MIN_LENGTH = 5
MAX_LENGTH = 15


def get_valid_string(min_len, max_len):
    while True:
        text = input(f"Enter a string ({min_len}-{max_len} characters): ")
        length = len(text)

        if min_len <= length <= max_len:
            print(f"You entered a valid string, {length} characters.")
            return text
        elif length > max_len:
            print(f"Too long ({length} characters), please enter a new one.")
        else:
            print(f"Too short ({length} characters), please enter a new one.")


def main():
    get_valid_string(MIN_LENGTH, MAX_LENGTH)
    print("Thank you for using the program.")


if __name__ == "__main__":
    main()
