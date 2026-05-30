import random
import string


def check_strength(password, used_pools_count, length):
    """Evaluates the strength of the generated password."""
    score = 0

    # Length evaluation
    if length >= 16:
        score += 3
    elif length >= 12:
        score += 2
    elif length >= 8:
        score += 1

    # Character diversity evaluation
    score += used_pools_count

    # Determine strength label
    if score <= 3:
        return "🔴 Weak (Easy to crack)"
    elif score == 4:
        return "🟡 Medium (Acceptable for basic accounts)"
    elif score == 5:
        return "🟢 Strong (Secure)"
    else:
        return "🔥 Excellent (Highly Secure)"


def generate_password():
    print("--- 🔐 Advanced Password Generator 🔐 ---\n")

    # Get desired password length with input validation
    while True:
        try:
            length = int(input("Enter the desired length of the password: "))
            if length < 4:
                print("❌ Password should be at least 4 characters long.\n")
                continue
            break
        except ValueError:
            print("❌ Invalid input. Please enter a valid number.\n")

    # Feature Toggles
    print("\nConfigure Password Settings (y/n):")
    use_upper = input("Include Uppercase letters? (A-Z): ").lower().strip() == "y"
    use_lower = input("Include Lowercase letters? (a-z): ").lower().strip() == "y"
    use_digits = input("Include Numbers? (0-9): ").lower().strip() == "y"
    use_symbols = input("Include Special Symbols? (!@#$%^&*...): ").lower().strip() == "y"
    exclude_ambiguous = (
        input("Exclude ambiguous characters? (e.g., l, 1, I, o, 0, O): ")
        .lower()
        .strip()
        == "y"
    )

    # Define base character pools
    upper_pool = string.ascii_uppercase
    lower_pool = string.ascii_lowercase
    digits_pool = string.digits
    symbols_pool = "!@#$%^&*()_+{}:<>?[]"

    # Handle ambiguous character removal
    if exclude_ambiguous:
        ambiguous = "l1Io0O"
        upper_pool = "".join(c for c in upper_pool if c not in ambiguous)
        lower_pool = "".join(c for c in lower_pool if c not in ambiguous)
        digits_pool = "".join(c for c in digits_pool if c not in ambiguous)

    # Build active pools list based on user choices
    active_pools = []
    if use_upper:
        active_pools.append(upper_pool)
    if use_lower:
        active_pools.append(lower_pool)
    if use_digits:
        active_pools.append(digits_pool)
    if use_symbols:
        active_pools.append(symbols_pool)

    # Fallback if the user rejected everything
    if not active_pools:
        print(
            "\n⚠️ No options selected! Defaulting to Lowercase + Numbers."
        )
        active_pools = [lower_pool, digits_pool]

    # Step 1: Ensure structural compliance (at least one character from each selected pool)
    password_chars = []
    for pool in active_pools:
        password_chars.append(random.choice(pool))

    # Step 2: Fill up the remaining length of the password
    full_combined_pool = "".join(active_pools)
    remaining_length = length - len(password_chars)

    for _ in range(remaining_length):
        password_chars.append(random.choice(full_combined_pool))

    # Step 3: Shuffle the list so the guaranteed characters aren't always at the beginning
    random.shuffle(password_chars)
    final_password = "".join(password_chars)

    # Strength Assessment
    strength = check_strength(final_password, len(active_pools), length)

    # Output Presentation
    print("\n" + "=" * 40)
    print(f" Your Password :  {final_password}")
    print(f" Strength Rating:  {strength}")
    print("=" * 40)


if __name__ == "__main__":
    generate_password()