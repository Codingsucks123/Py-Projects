import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


print("Welcome to the PyPassword Generator !")
let=int(input("How many letters would u like in pass? "))
sym=int(input("How many symbols would u like? "))
num=int(input("How many numbers would u like? "))

password=""

for char in range(1,let+1): # Eg:4 letters, here +1 cuz we need range 1-4
    # Shortcut without var like before hehehe:
    password+=random.choice(letters)

for char in range(1,sym+1):
    password+=random.choice(symbols)  

for char in range(num):
    password+=random.choice(numbers)
print(password)

# Or we can create like this:
# for char in range(0,let) 

