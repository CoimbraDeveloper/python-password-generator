from generator import generate_password

def ask_use(question):
    while True:
        choice = input(f"{question} (y/n):").strip().lower()
        if choice in ["y", "yes"]:
            return True
        
        elif choice in ["n", "no", "not"]:
            return False
        
        else:
            print("Just type 'y' for yes or 'n' for not.")

def main():
    print("############ Custom Password Generator ############")

    try:
        length = int(input("Enter password length: "))
    except ValueError:
        print("Invalid input! Using default size = 10.")
        length = 10

    use_digits = ask_use("Include numbers?")
    use_specials = ask_use("Include special characters?")
    use_lower = ask_use("Include lowercase letters?")
    use_upper = ask_use("Include UPPERCASE letters?")

    exclude_chars = input("Enter prohibited characters or leave empty: ").strip()

    try:
        password = generate_password(
            length = length,
            use_digits = use_digits,
            use_specials = use_specials,
            use_lower = use_lower, 
            use_upper = use_upper,
            exclude_chars = exclude_chars
        )
        print("\n Generated password:", password)

    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()