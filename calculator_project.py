from calc import calcart
print(calcart)
def add(n1,n2):
    return n1+n2

# Can also use fn like this:
# my_fav_op=add
# print(my_fav_op(2,3))

# TODO: Write out the other three functions-sub,mul and div

def subtract(n1,n2):return n1-n2
def multiply(n1,n2):return n1*n2
def division(n1,n2):return n1/n2

#TODO: Add these functions into a dictionary as the values. Keys= "+", "-", "*", "/"

operations={
    "+":add,
   "-": subtract,
    "*":multiply,
    "/":division,
}

#TODO:Use the dictionary operations to perform the calculations. Multiply 4*8 using the dictionary
# print(operations["*"](4,8))

def calculator():
 n1=int(input("Enter number1: "))

 while True:
   
    op=input("Choose an operator from +, -, *, / : ")
    n2=int(input("Enter number2: "))

    answer=operations[op](n1,n2)
    print(f"{n1} {op} {n2} = {answer}")
    should_continue=input("Want to continue with ongoing result ? Yes/No ").lower()
   
    if should_continue=="no":
        print("\n"*20)
        calculator()
    else:
        n1=answer
        print(answer)

calculator()        



            



