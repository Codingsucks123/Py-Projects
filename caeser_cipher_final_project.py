alphabet=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def caeser(original_text,shift_amount,encode_or_decode):
     op_text=""
     if encode_or_decode=="decode":
                shift_amount *= -1
     for letter in original_text:
        if letter not in alphabet:
             op_text+=letter
        else:     
            shifted_position=alphabet.index(letter)+shift_amount
            shifted_position%=len(alphabet) 
            op_text+=alphabet[shifted_position]
     print(f"Here is ur {encode_or_decode}d result: {op_text}") 


should_continue=True  

while should_continue:
    print("Welcome to the CAESER_CIPHER GAME !")
    direction=input("Type 'encode' to encrypt and 'decode' to decrypt:\n ").lower()
    text=input("Type ur message:\n").lower()
    shift=int(input("Type the shift number: "))

    caeser(original_text=text,shift_amount=shift,encode_or_decode=direction)     
     
    restart=input("Type 'yes' if u want to go again 'no' if u don't want to\n").lower()
    if restart=="no":
        should_continue=False
        print("Goodbye !")
