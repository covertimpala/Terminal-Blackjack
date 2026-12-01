import random
from colorama import Fore, Back, Style, init
import time

init()
#class Card:
#    def __init__(self, suit, rank):
#        self.suit = suit
#        self.rank = rank
#
#    def get_rank(self):
#        if 
#        return self.rank
#
#    def get_suit(self):
#        return self.suit

USE_MULTIDECK_SHOE = True
MULTIDECK_SHOE_DECK_SIZE = 4

class Deck:
    def __init__(self, card:list):
        self.card = card

    def shuffle(self):
        random.shuffle(self.card)
        return self.card

    def deal(self):
        return self.card.pop()

class Hand():
    def __init__(self, deck, dealer:bool):

        self.deck = deck
        self.dealer = dealer
        self.cards = []
        self.value = 0

    def add_card(self):
        self.cards.append(self.deck.deal())
        #print(self.cards)
        self.get_value()


    def get_value(self):
        self.value = 0
        ace_count = 0
        for i in self.cards:
            if i[1] > 1:
                self.value += i[1] if i[1] < 11 else 10 #add normal cards (max +10 min +2)
            else:
                ace_count += 1
        for i in range(ace_count): #add aces (can be 1 or 11)
            self.value += 1
        for i in range(ace_count):
            self.value += 10 if self.value + 10 <= 21 else 0
        return self.value

    def convert_card(self, card):
        if card[1] == 1:
            return (card[0], "A")
        
        elif card[1] == 11:
            return (card[0], "J")
        
        elif card[1] == 12:
            return (card[0], "Q")
        
        elif card[1] == 13:
            return (card[0], "K")
        
        return card

    def display_card_image(self, cards):
        cards = self.convert_card(cards)
        if cards[0] == "♥" or cards[0] == "♦":#"♥", "♦", "♠", "♣"
            color = Back.BLACK+Fore.LIGHTRED_EX
            #print("RED")
        else:
            color = Back.BLACK+Fore.LIGHTBLUE_EX
            #print("BLUE")

        if cards[0] == "#":
            color = Back.BLACK+Fore.BLACK
            return [ 
color+" ___ " + Style.RESET_ALL,
color+f"|{cards[1]}# |" + Style.RESET_ALL,
color+f"|#{cards[0]}#|" + Style.RESET_ALL,
color+f"|_#{cards[1]}|" + Style.RESET_ALL]
        elif cards[1] == 10: #10 is a special case containing 2 chars
            return [ 
color+" ___ " + Style.RESET_ALL,
color+f"|{cards[1]} |" + Style.RESET_ALL,
color+f"| {cards[0]} |" + Style.RESET_ALL,
color+f"|_{cards[1]}|" + Style.RESET_ALL]
        else:
            return [ 
color+" ___ " + Style.RESET_ALL,
color+f"|{cards[1]}  |" + Style.RESET_ALL,
color+f"| {cards[0]} |" + Style.RESET_ALL,
color+f"|__{cards[1]}|" + Style.RESET_ALL]


    def display(self, show_dealer=False):
        if not show_dealer and self.dealer:
            cards = []
            cards.append(self.display_card_image(("#", "#")))
            cards.append(self.display_card_image(self.cards[1]))
        else:
            cards = []
            for i in self.cards:
                cards.append(self.display_card_image(i))

        lines = ["", "", "", ""]
        for i in cards:
            lines[0] += f"   {i[0]}"
            lines[1] += f"   {i[1]}"
            lines[2] += f"   {i[2]}"
            lines[3] += f"   {i[3]}"
        for i in lines:
            print(i)

class Money:
    def __init__(self, amount:int=5000):
        self.amount = amount
        self.bet = 0

    def add_money(self, amount=None):
        if amount == None:
            print(Fore.GREEN + f"Adding {2*self.bet} to your account with balance {self.amount}" + Style.RESET_ALL)
            self.amount += 2*self.bet
            print(Fore.YELLOW + f"New balance: {self.amount}" + Style.RESET_ALL)
        else:
            self.amount += amount

    def sub_money(self, amount=None):
        if amount == None:
            self.amount -= self.bet
        else:
            self.amount -= amount

    def get_bet(self, max_bet):
        if max_bet <= self.amount and max_bet > 0:
            self.bet += max_bet
            print(Fore.YELLOW + f"Current bet: {self.bet}" + Style.RESET_ALL)
            self.sub_money(max_bet)
        else:
            raise ValueError

class Game:
    def __init__(self, card_deck, money, last_bet=None):
        self.deck = Deck(card_deck)

        if len(self.deck.card) == MULTIDECK_SHOE_DECK_SIZE*52 or not USE_MULTIDECK_SHOE:
            self.deck.shuffle()

        self.money = money

        while True:
            if last_bet == None:
                while True:
                    try:
                        self.bet = int(input(f"Insert bet amount (max_bet -> {self.money.amount})\n--->"))
                        break
                    except:
                        print("Invalid amount or input")
            else:
                self.bet = last_bet

            
            try:
                self.money.get_bet(self.bet)
                break
            except:
                last_bet = None


        self.dealer = Hand(self.deck, True)
        self.dealer.add_card()
        self.dealer.add_card()

        self.player = Hand(self.deck, False)
        self.player.add_card()
        self.player.add_card()

    def show_hands(self, show_dealer=False, only_dealer=False, only_player=False):
        if not only_player:
            print(Fore.LIGHTMAGENTA_EX)
            print("Dealer Hand:", self.dealer.get_value() if show_dealer else "???")
            self.dealer.display(show_dealer)
            print(Style.RESET_ALL)

        if not only_dealer:
            print("\nPlayer Hand:", self.player.get_value())
            self.player.display()

    def check_win(self):
        if self.dealer.value < 17:
            while self.dealer.value < 17:
                self.dealer.add_card()
                self.show_hands(True, True)
                time.sleep(1)
            self.show_hands(True, only_player=True)
        else:
            self.show_hands(True)
        print()

        if  (self.dealer.value <=21 or self.player.value > 21) and (self.dealer.value >= self.player.value or self.player.value > 21): #Check player win condition
            print(Back.RED + "===========================" + Style.RESET_ALL + "\n" + Fore.RED + "Player Loses" + Style.RESET_ALL + "\n" + Back.RED + "===========================" + Style.RESET_ALL)
            
        else:
            print(Back.GREEN + "===========================" + Style.RESET_ALL + "\n" + Fore.GREEN + "Player Wins!" + Style.RESET_ALL + "\n" + Back.GREEN + "===========================" + Style.RESET_ALL)
            self.money.add_money()

        return "Game Over"

    def get_move(self):
        if self.player.value > 21: #check player automatic loose condition
            return self.check_win()

        elif self.player.value == 21: #check player automatic win condition
            return self.check_win()
        
        self.show_hands()

        move = input(Fore.YELLOW + "Your Move: \n[1] Hit \n[2] Stand \n[3] Double down\n--->" + Style.RESET_ALL)
        if move == "1":
            self.player.add_card()
            if self.player.value > 21:
                return self.check_win()

        elif move == "2":
            return self.check_win()
        
        elif move == "3":
            try:
                self.money.get_bet(self.money.bet)
                self.player.add_card()
                return self.check_win()
            except ValueError:
                print(Fore.RED + "Insufficient funds to complete this action" + Style.RESET_ALL)
        else:
            print(Fore.RED + "Invalid input" + Style.RESET_ALL)

        
def create_deck():
    card = []
    for p in range(MULTIDECK_SHOE_DECK_SIZE if USE_MULTIDECK_SHOE else 1):
        for i in ["♥", "♦", "♠", "♣"]:
            for n in range(13):
                card.append((i,n+1))
    #print(card)
    return card

card = create_deck()
money = Money()
game = Game(card, money)
while True:
    game_over = game.get_move()
    if game_over == "Game Over":
        money.bet = 0
        if money.amount == 0:
            print(Fore.RED + "Bust!\nYou ran out of money!" + Style.RESET_ALL)
            break
        print(f"Your balance: {money.amount}")
        replay = input(Fore.YELLOW + "Play again? (y/n)\nPress enter to continue with the same bet\n-->" + Style.RESET_ALL)
        if replay == "y":
            last_bet = None
        elif replay == "":
            last_bet = game.bet
            
        else:
            break

        if len(card) <= MULTIDECK_SHOE_DECK_SIZE*52*0.25 or not USE_MULTIDECK_SHOE: #when deck is less than 25% of original pack
            card = create_deck()
        game = Game(card, money, last_bet)
