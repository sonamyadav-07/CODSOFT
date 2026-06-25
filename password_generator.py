"""
Smart Password Generator
-------------------------
Generates random passwords based on user-defined length and complexity.
Also rates the strength of the generated password.

Author: <Sonam>
"""

import random
import string


class PasswordGenerator:
    """Handles password creation logic and strength evaluation."""

    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    def build_character_pool(self, use_upper, use_digits, use_symbols):
        """Builds the pool of characters based on user's complexity choice."""
        pool = self.lowercase
        if use_upper:
            pool += self.uppercase
        if use_digits:
            pool += self.digits
        if use_symbols:
            pool += self.symbols
        return pool

    def generate(self, length, use_upper=True, use_digits=True, use_symbols=True):
        pool = self.build_character_pool(use_upper, use_digits, use_symbols)

        if not pool:
            return None

        password_chars = [random.choice(pool) for _ in range(length)]

        # Ensure at least one character from each selected category (better quality)
        if use_upper:
            password_chars[0] = random.choice(self.uppercase)
        if use_digits:
            password_chars[min(1, length - 1)] = random.choice(self.digits)
        if use_symbols:
            password_chars[min(2, length - 1)] = random.choice(self.symbols)

        random.shuffle(password_chars)
        return "".join(password_chars)

    def check_strength(self, password):
        """Rates password strength based on length and character variety."""
        score = 0
        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
        if any(c.isupper() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(c in self.symbols for c in password):
            score += 1

        if score <= 2:
            return "Weak 🔴"
        elif score <= 4:
            return "Moderate 🟡"
        else:
            return "Strong 🟢"


def get_yes_no(prompt):
    answer = input(prompt + " (y/n): ").strip().lower()
    return answer == "y"


def main():
    generator = PasswordGenerator()

    print("========== SMART PASSWORD GENERATOR ==========")

    while True:
        try:
            length = int(input("\nEnter desired password length (min 4): "))
            if length < 4:
                print("⚠ Length should be at least 4 characters.")
                continue
        except ValueError:
            print("⚠ Please enter a valid number.")
            continue

        use_upper = get_yes_no("Include uppercase letters?")
        use_digits = get_yes_no("Include numbers?")
        use_symbols = get_yes_no("Include special symbols?")

        password = generator.generate(length, use_upper, use_digits, use_symbols)
        strength = generator.check_strength(password)

        print("\n" + "-" * 40)
        print(f"Generated Password : {password}")
        print(f"Password Strength  : {strength}")
        print("-" * 40)

        again = get_yes_no("\nGenerate another password?")
        if not again:
            print("\n👋 Thank you for using Smart Password Generator!\n")
            break


if __name__ == "__main__":
    main()