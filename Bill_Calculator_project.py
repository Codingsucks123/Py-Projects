# Eg. To get the answer: print(round(150*1.12/5,2)) 

print("Welcome to the tip calculator !")
bill=int(input("What was the total bill? $"))
tip=int(input("How much percent tip would u like to give?10, 12, or 15? "))/100
ppl=int(input("How many people to split the bill? "))
each_person=(round((bill*tip+bill)/ppl,2))
print(f"Each person should pay: ${each_person}")

 
