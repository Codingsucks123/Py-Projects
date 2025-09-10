import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


print("Welcome to the PyPassword Generator !")
let=int(input("How many letters would u like in pass? "))
sym=int(input("How many symbols would u like? "))
num=int(input("How many numbers would u like? "))

password=[] 
# If it were a string like prev one the below error will come
# TypeError: 'str' object does not support item assignment


for _ in range(let): # Can also use append for new pass creation, '_' means that "idc abt this value"
    password+=random.choice(letters)

for _ in range(sym):
    password+=random.choice(symbols)  

for _ in range(num): 
    password+=random.choice(numbers)
# print(password) Before shuffle
random.shuffle(password) # Can also be replicted by for loop
# print(password) # Shuffled but still a list

# Here we want a password looking like a string not like a list to convert:
shuffled_pass="".join(password) # Cannot append list to a str so used 'join', error:- AttributeError: 'str' object has no attribute 'append'
print(f"Your password is: {shuffled_pass}")


# More ezy version(copilot):

# import random

# letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVW_
# numbers = '0123456789'
# symbols = '!#$%&()*+'

# print("Welcome to the PyPassword Generator!")

# let = int(input("How many letters would you like in the password? "))
# sym = int(input("How many symbols would you like? "))
# num = int(input("How many numbers would you like? "))

# password_list = random.sample(letters, let) + random.sample(symbols, sym) + random.sample(numbers, num) # Using sample also prevents dupes
# random.shuffle(password_list)

# password = "".join(password_list)
# print(f"Your generated password: {password}")



# More optimized version (copilot):

# import random
# import string

# # Character pools
# letters = string.ascii_letters  # a-z + A-Z
# numbers = string.digits         # 0-9
# symbols = '!#$%&()*+'

# print("🔐 Welcome to the PyPassword Generator!")

# # Input validation
# try:
#     let = int(input("How many letters would you like in your password? "))
#     sym = int(input("How many symbols would you like? "))
#     num = int(input("How many numbers would you like? "))
# except ValueError:
#     print("❌ Please enter valid numbers.")
#     exit()

# # Check if sample size is valid
# if let > len(letters) or sym > len(symbols) or num > len(numbers):
#     print("⚠️ Requested characters exceed available unique characters. Consider reducing the counts or allowing duplicates.")
#     exit()

# # Generate password components
# password_chars = (
#     random.sample(letters, let) +
#     random.sample(symbols, sym) +
#     random.sample(numbers, num)
# )

# # Shuffle and join
# random.shuffle(password_chars)
# password = ''.join(password_chars)

# print(f"✅ Your secure password is: {password}")