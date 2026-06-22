import random
import string

# Get length from user
length = int(input("Enter the desired password length: "))

if length < 4:
    print("Password length must be at least 4 to include all character types.")
else:
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

    all_characters = string.ascii_letters + string.digits + string.punctuation
    password += [random.choice(all_characters) for _ in range(length - 4)]

    random.shuffle(password)
    password = ''.join(password)

    print("\nGenerated Strong Password:")
    print(password)
