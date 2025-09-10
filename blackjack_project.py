import random

def deal_card():
    """Returns a random card from the deck"""
    cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
    return random.choice(cards)

def calculate_score(cards):
    """Take a list of cards and return the score calculated from the cards"""
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1) # Convert Ace from 11 to 1
    return sum(cards)
 
def compare(u_score, c_score):
    if u_score == c_score:
        return "It's a Draw"
    elif c_score == 0:
        return "Lose, opponent has a blackjack"
    elif u_score == 0:
        return "You win, you have a blackjack"
    elif u_score > 21:
        return "You went over, You lose"
    elif c_score > 21:
        return "Opponent went over, You win"
    elif u_score > c_score:
        return "You win"
    else:
        return "You lose"

# 🚀 Game loop starts here
while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == 'y':
    user_cards = []
    computer_cards = []
    is_gameover = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_gameover:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"\nYour cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_gameover = True
        else:
            should_deal = input("Type 'y' to get another card, type 'n' to pass: ")
            if should_deal == 'y':
                user_cards.append(deal_card())
            else:
                is_gameover = True

    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"\nYour final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))