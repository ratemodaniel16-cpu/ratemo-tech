
import secrets
import string

print("=" * 45)
print("       RATEMO TECH PASSWORD GENERATOR")
print("=" * 45)


def generate_password():
    print("\n--- PASSWORD SETTINGS ---")

    try:
        length = int(input("Enter password length (8-64): "))

        if length < 8 or length > 64:
            print("Please choose a length between 8 and 64.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    print("\nChoose character types:")
    print("1. Lowercase letters")
    print("2. Uppercase letters")
    print("3. Numbers")
    print("4. Symbols")

    choices = input(
        "\nEnter choices (e.g. 1234): "
    ).strip()

    characters = ""

    if "1" in choices:
        characters += string.ascii_lowercase

    if "2" in choices:
        characters += string.ascii_uppercase

    if "3" in choices:
        characters += string.digits

    if "4" in choices:
        characters += "!@#$%^&*()-_=+?"

    if not characters:
        print("Please select at least one character type.")
        return

    password = "".join(
        secrets.choice(characters)
        for _ in range(length)
    )

    print("\n" + "=" * 45)
    print("YOUR GENERATED PASSWORD")
    print("=" * 45)
    print(password)
    print("=" * 45)

    print("Password generated successfully!")


while True:
    print("\nMAIN MENU")
    print("1. Generate Password")
    print("2. Exit")

    choice = input("\nChoose an option: ").strip()

    if choice == "1":
        generate_password()

    elif choice == "2":
        print("\nThank you for using Ratemo Tech!")
        break

    else:
        print("Invalid choice. Try again.")
