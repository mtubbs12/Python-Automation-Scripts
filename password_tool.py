import re
import secrets
import string


def generate_password(length: int = 16) -> str:
    """Generates a cryptographically secure random password."""
    if length < 8:
        length = 8

    # Guarantee at least one character from each category
    password_chars = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
        secrets.choice("!@#$%^&*()-_=+"),
    ]

    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    password_chars.extend(secrets.choice(alphabet) for _ in range(length - 4))
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def check_strength(password: str) -> tuple[str, list[str]]:
    """Evaluates password complexity and returns a rating plus improvement tips."""
    checks = {
        "At least 12 characters": len(password) >= 12,
        "Contains uppercase letter": bool(re.search(r"[A-Z]", password)),
        "Contains lowercase letter": bool(re.search(r"[a-z]", password)),
        "Contains a digit": bool(re.search(r"\d", password)),
        "Contains a special character": bool(re.search(r"[!@#$%^&*()\-\_=+\[\]{};:,.<>?]", password)),
    }

    score = sum(checks.values())
    feedback = [rule for rule, passed in checks.items() if not passed]

    if score == 5:
        rating = "STRONG"
    elif score >= 3:
        rating = "MODERATE"
    else:
        rating = "WEAK"

    return rating, feedback


def main() -> None:
    print("=" * 45)
    print("   PASSWORD GENERATOR & STRENGTH CHECKER")
    print("=" * 45)
    print("1. Generate a secure password")
    print("2. Check an existing password's strength")
    choice = input("\nSelect an option (1 or 2): ").strip()

    if choice == "1":
        raw_len = input("Desired length (default 16): ").strip()
        length = int(raw_len) if raw_len.isdigit() else 16
        pwd = generate_password(length)
        rating, _ = check_strength(pwd)
        print(f"\nGenerated Password : {pwd}")
        print(f"Strength Rating    : {rating}")
    elif choice == "2":
        pwd = input("Enter password to evaluate (not stored): ")
        rating, feedback = check_strength(pwd)
        print(f"\nStrength Rating: {rating}")
        if feedback:
            print("Recommendations:")
            for item in feedback:
                print(f"  - {item}")
        else:
            print("Meets all recommended complexity standards.")
    else:
        print("Invalid option. Run the script again and choose 1 or 2.")


if __name__ == "__main__":
    main()