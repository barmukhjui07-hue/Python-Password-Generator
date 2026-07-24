import secrets
import string
print("PYTHON PASSWORD GENERATOR")
length = int(input("Enter desired password length:"))
letters = string.ascii_letters 
digits = string.digits 
symbols = string.punctuation

all_characters = letters + digits + symbols
password = ""
for i in range(length):
    password += secrets.choice(all_characters)
print("Your Generated Password:", password)
print("Thank You!")
