import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits  = "0123456789"
symbols = "!@#$%^&*()-_=+[]{};:,.<>?/"


characters = letters + digits + symbols


while True:
    try:
        length = int(input("Enter desired password length: "))
        if length <= 0:
            print("Please enter a positive number.")
            continue
        break
    except ValueError:
        print("Please enter a valid integer.")

password_chars = []


for i in range(length):
    ch = random.choice(characters)   
    password_chars.append(ch)         
    


password = "".join(password_chars)


print("Generated password:", password)
