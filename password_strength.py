def has_uppercase(password):
    for char in password:
        if char.isupper():
            return True
    return False
def has_lowercase(password):
    for char in password:
        if char.islower():
            return True
    return False
def has_digit(password):
    for char in password:
        if char.isdigit():
            return True
    return False
def has_symbol(password):
    symbols = "!@#$%^&*()-_=+"
    for char in password:
        if char in symbols:
            return True
    return False

def check_password_strength(password):
    score = 0
    feedback = []
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 character")
    if has_uppercase(password):
        score += 1
    else:
        feedback.append("Add uppercase letter")
    if has_lowercase(password):
        score += 1
    else:
        feedback.append("Add lowercase letters")
    if has_digit(password):
        score += 1
    else:
        feedback.append("Add numbers")
    if has_symbol(password):
        score += 1
    else:
        feedback.append("Add symbols")

    return score,feedback

def main():
    print("===== Password strength Checker =====")

    while True:
        password = input("Enter your Password :")
        score,feedback = check_password_strength(password)

        print("\n Password Strength Result")
        if score <=2:
            print("Weak")
        elif score <=4:
            print("Medium")
        else:
            print("Strong")

        if feedback:
            print("\n Suggestions to improve your password:")
            for tip in feedback:
                print("-", tip)
        else:
            print("\nGreat Job! Your password is strong.")

        choice = input("\ncheck another password? (yes/no): ").lower()
        if choice != "yes":
            print("\nGoodbye!")
            break
if __name__ == "__main__":
    main()