# # To clear the screen between the bids

# print("Hello")
# print("\n"*100)
# input("Type something: ")

from gavel_logo import logo
print(logo)
bids={} # If it were inside while loop the prev data will be deleted hence we'll be unable to compare
continue_bidding=True

# This highest one logic is out of the box here so itd better to use a fn for that:
def find_highest_bidder(bidding_dic):
    highest=0
    for bidder in bidding_dic:
        bid_amount=bidding_dic[bidder]
        if bid_amount>highest:
            highest=bid_amount
            winner=bidder

    print(f"The winner is {winner} with a bid of {highest}$")        

while continue_bidding:
    name=input("What is ur name?: ")
    price=int(input("What is ur bid?: $"))
    bids[name]=price
    should_continue=input("Are there any other bidders? Type 'yes' or 'no'? ").lower()
    if(should_continue=="no"):
        continue_bidding=False
        find_highest_bidder(bids)
    elif(should_continue=="yes"):
        print("\n"*20)


# Copilot ezy version:
# from gavel_logo import logo

# print(logo)

# bids = {}

# def find_highest_bidder(bidding_dict):
#     highest_bid = max(bidding_dict.values())
#     winner = [name for name, bid in bidding_dict.items() if bid == highest_bid][0]
#     print(f"The winner is {winner} with a bid of ${highest_bid}")

# while True:
#     name = input("What is your name?: ")
#     price = int(input("What is your bid?: $"))
#     bids[name] = price

#     should_continue = input("Are there any other bidders? Type 'yes' or 'no': ").lower()
#     if should_continue == "no":
#         find_highest_bidder(bids)
#         break
#     print("\n" * 20)  # Simulate clearing screen






