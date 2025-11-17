import random
import string

print("🔐 Random Password Generator")

choice = input("Do you want an 8-digit password? (yes/no): ").lower()

if choice == "yes":
    length = 8
else:
    length = int(input("Enter custom password length: "))

characters = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(characters) for _ in range(length))

print("\nGenerated Password:", password)
