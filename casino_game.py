
import random

# ---------- GAME SETTINGS ----------
STARTING_MONEY = 1000
TOTAL_DAYS = 5

# Money needed and turns allowed for each day (Day 1 is the first number)
QUOTAS = [1500, 2500, 4000, 6500, 10000]
TURNS = [12, 12, 12, 12, 15]
FLOORS = ["Ground Floor", "The Mezzanine", "High Roller Lounge", "The Penthouse", "The Vault"]


# ---------- HELPER FUNCTIONS ----------
def show_intro():
    print("=" * 50)
    print("        HIGH-STAKES CASINO SURVIVAL")
    print("=" * 50)
    print("You and your friends owe a huge debt to a loan shark.")
    print(f"Now you are trapped in his casino with ${STARTING_MONEY} to share.")
    print(f"You have {TOTAL_DAYS} days. Each day he sets a money quota.")
    print("Reach it before your turns run out to move up a floor.")
    print("Beat Day 5 and you pay off the debt and escape!\n")


def show_status(day, balance, quota, turns_left):
    print("\n" + "-" * 50)
    print(f"DAY {day} - {FLOORS[day - 1]}")
    print(f"Money: ${balance}   Quota: ${quota}   Turns left: {turns_left}")
    if balance >= quota:
        print("Quota reached! End the day, or keep gambling for extra cash.")
    else:
        print(f"You still need ${quota - balance} more.")
    print("-" * 50)


def get_bet(max_bet):
    # Keeps asking until the player types a valid bet
    while True:
        text = input(f"How much do you want to bet? (1-{max_bet}): ")
        if text.isdigit() and int(text) >= 1 and int(text) <= max_bet:
            return int(text)
        print(f"Please type a whole number from 1 to {max_bet}.")


# ---------- BLACKJACK ----------
def play_blackjack(balance):
    print("\n--- BLACKJACK ---")
    print("Get closer to 21 than the dealer without going over.")
    print("Aces always count as 11 in this version.")

    # Card values (the four 10s are 10, J, Q and K)
    cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]

    bet = get_bet(balance)
    balance = balance - bet

    # Deal two cards each
    player = random.choice(cards) + random.choice(cards)
    dealer_first = random.choice(cards)
    dealer = dealer_first + random.choice(cards)
    print(f"Dealer is showing: {dealer_first}")
    print(f"You have: {player}")

    # Player's turn
    playing = True
    while playing and player < 21:
        move = input("Hit or stand? (h/s): ").lower()
        if move == "h":
            player = player + random.choice(cards)
            print(f"You now have: {player}")
        elif move == "s":
            playing = False
        else:
            print("Type h or s.")

    if player > 21:
        print("Bust! You went over 21.")
        return balance

    # Dealer's turn: keeps drawing until they have 17 or more
    while dealer < 17:
        dealer = dealer + random.choice(cards)
    print(f"Dealer has: {dealer}")

    # Work out who won
    won = 0
    if dealer > 21:
        print("The dealer went bust. You win!")
        won = bet * 2
    elif player > dealer:
        print("You beat the dealer!")
        won = bet * 2
    elif player == dealer:
        print("It's a tie. You get your bet back.")
        won = bet
    else:
        print("The dealer wins.")

    balance = balance + won
    return balance


# ---------- ROULETTE ----------
def play_roulette(balance):
    print("\n--- ROULETTE ---")
    print("1) Red (pays 2x)")
    print("2) Black (pays 2x)")
    print("3) One number from 0-36 (pays 36x)")

    choice = ""
    while choice != "1" and choice != "2" and choice != "3":
        choice = input("Your bet type (1-3): ")

    # If they picked a number, ask which one
    pick = -1
    if choice == "3":
        while pick < 0 or pick > 36:
            text = input("Which number (0-36)? ")
            if text.isdigit():
                pick = int(text)

    bet = get_bet(balance)
    balance = balance - bet

    # Spin the wheel
    red_numbers = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
    number = random.randint(0, 36)
    if number == 0:
        color = "green"
    elif number in red_numbers:
        color = "red"
    else:
        color = "black"
    print(f"The ball lands on {number} ({color}).")

    # Work out the winnings
    won = 0
    if choice == "1" and color == "red":
        won = bet * 2
    elif choice == "2" and color == "black":
        won = bet * 2
    elif choice == "3" and number == pick:
        won = bet * 36

    if won > 0:
        print(f"You win ${won}!")
    else:
        print("You lose your bet.")

    balance = balance + won
    return balance


# ---------- SLOTS ----------
def play_slots(balance):
    print("\n--- SLOTS ---")
    print("3 matching symbols pays 10x your bet.")
    print("2 matching symbols gives your bet back.")
    symbols = ["CHERRY", "LEMON", "BELL", "DIAMOND", "SEVEN"]

    # Ask how many spins in a row
    spins = 0
    while spins < 1 or spins > 5:
        text = input("How many spins in a row? (1-5): ")
        if text.isdigit():
            spins = int(text)

    # Can't spin more times than you have dollars
    if spins > balance:
        spins = balance
        print(f"You can only afford {spins} spin(s).")

    max_bet = balance // spins
    bet = get_bet(max_bet)

    total_cost = bet * spins
    balance = balance - total_cost
    total_won = 0

    for spin in range(spins):
        a = random.choice(symbols)
        b = random.choice(symbols)
        c = random.choice(symbols)

        if a == b and b == c:
            won = bet * 10
        elif a == b or b == c or a == c:
            won = bet
        else:
            won = 0

        print(f"Spin {spin + 1}: {a} | {b} | {c}  -> won ${won}")
        total_won = total_won + won

    balance = balance + total_won
    print(f"You spent ${total_cost} and won ${total_won}.")
    return balance


# ---------- PLINKO ----------
def play_plinko(balance):
    print("\n--- PLINKO ---")
    print("A ball falls down the board and lands in a slot.")
    print("1) Low risk")
    print("2) Medium risk")
    print("3) High risk")

    risk = ""
    while risk != "1" and risk != "2" and risk != "3":
        risk = input("Risk level (1-3): ")

    # Each risk level has its own list of multipliers (centre = most likely)
    if risk == "1":
        slots = [5, 2, 1.2, 0.9, 0.6, 0.9, 1.2, 2, 5]
    elif risk == "2":
        slots = [13, 3, 1.3, 0.7, 0.4, 0.7, 1.3, 3, 13]
    else:
        slots = [26, 4, 1.5, 0.3, 0.2, 0.3, 1.5, 4, 26]
    print(f"Slot multipliers: {slots}")

    bet = get_bet(balance)
    balance = balance - bet

    # The ball bounces left or right 8 times
    position = 0
    for row in range(8):
        if random.randint(0, 1) == 1:
            position = position + 1

    multiplier = slots[position]
    won = int(bet * multiplier)
    print(f"The ball lands in slot {position + 1}: {multiplier}x")
    print(f"You win ${won}.")

    balance = balance + won
    return balance


# ---------- MINESWEEPER ----------
def show_grid(shown):
    # Prints the 3x3 grid, one row at a time
    print()
    for row in range(3):
        print(shown[row * 3], shown[row * 3 + 1], shown[row * 3 + 2])
    print()


def play_minesweeper(balance):
    print("\n--- MINESWEEPER ---")
    print("A 3x3 grid hides 2 mines. Pick tiles to find the safe ones.")
    print("Every safe tile raises your multiplier. Cash out any time,")
    print("but if you hit a mine you lose your bet.")

    # Multiplier for each number of safe tiles found (0 to 7)
    multipliers = [1, 1.2, 1.5, 2, 3, 5, 8, 15]

    bet = get_bet(balance)
    balance = balance - bet

    # Hide 2 mines in random spots
    tiles = ["safe", "safe", "safe", "safe", "safe", "safe", "safe", "safe", "safe"]
    mines_placed = 0
    while mines_placed < 2:
        spot = random.randint(0, 8)
        if tiles[spot] == "safe":
            tiles[spot] = "mine"
            mines_placed = mines_placed + 1

    shown = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    safe_found = 0
    playing = True

    while playing:
        show_grid(shown)
        print(f"Multiplier: {multipliers[safe_found]}x   Cash out now: ${int(bet * multipliers[safe_found])}")

        if safe_found == 0:
            text = input("Pick a tile (1-9): ").lower()
        else:
            text = input("Pick a tile (1-9) or type c to cash out: ").lower()

        if text == "c" and safe_found > 0:
            won = int(bet * multipliers[safe_found])
            print(f"You cash out with ${won}!")
            balance = balance + won
            playing = False

        elif text.isdigit() and int(text) >= 1 and int(text) <= 9 and shown[int(text) - 1] != "S":
            spot = int(text) - 1
            if tiles[spot] == "mine":
                # Show where all the mines were
                for i in range(9):
                    if tiles[i] == "mine":
                        shown[i] = "X"
                show_grid(shown)
                print("BOOM! You hit a mine and lost your bet.")
                playing = False
            else:
                shown[spot] = "S"
                safe_found = safe_found + 1
                if safe_found == 7:
                    won = int(bet * multipliers[safe_found])
                    show_grid(shown)
                    print(f"You found every safe tile! You win ${won}!")
                    balance = balance + won
                    playing = False
        else:
            print("That isn't a valid tile.")

    return balance


# ---------- MAIN PROGRAM ----------
def main():
    show_intro()
    balance = STARTING_MONEY
    day = 1
    alive = True

    # One pass of this loop = one day
    while day <= TOTAL_DAYS and alive == True:
        quota = QUOTAS[day - 1]
        turns_left = TURNS[day - 1]
        ended_early = False

        print(f"\n=== DAY {day}: {FLOORS[day - 1]} ===")
        if day == 2:
            print("Plinko is now unlocked!")
        elif day == 3:
            print("Minesweeper is now unlocked!")
        elif day == 4:
            print("High-Low is now unlocked!")
        elif day == 5:
            print("No new games. Reach the final quota to escape!")

        # Keep playing until turns run out, money runs out, or the player ends the day
        while turns_left > 0 and balance > 0 and ended_early == False:
            show_status(day, balance, quota, turns_left)
            print("1) Blackjack")
            print("2) Roulette")
            print("3) Slots")
            if day >= 2:
                print("4) Plinko")
            if day >= 3:
                print("5) Minesweeper")
            if day >= 4:
                print("6) High-Low (coming soon)")
            if balance >= quota:
                print("Q) End the day (quota met)")

            choice = input("Choose a game (number or name): ").lower()

            if choice == "1" or choice == "blackjack":
                balance = play_blackjack(balance)
                turns_left = turns_left - 1
            elif choice == "2" or choice == "roulette":
                balance = play_roulette(balance)
                turns_left = turns_left - 1
            elif choice == "3" or choice == "slots":
                balance = play_slots(balance)
                turns_left = turns_left - 1
            elif (choice == "4" or choice == "plinko") and day >= 2:
                balance = play_plinko(balance)
                turns_left = turns_left - 1
            elif (choice == "5" or choice == "minesweeper") and day >= 3:
                balance = play_minesweeper(balance)
                turns_left = turns_left - 1
            elif (choice == "6" or choice == "high-low" or choice == "highlow") and day >= 4:
                print("High-Low isn't finished yet!")
            elif choice == "q" and balance >= quota:
                ended_early = True
            else:
                print("That isn't a choice on the menu.")

        # What happened at the end of the day?
        if balance >= quota:
            if day == TOTAL_DAYS:
                print("\n" + "=" * 50)
                print("                 YOU ESCAPED!")
                print("=" * 50)
                print(f"You paid off the loan shark and walked out with ${balance}.")
            else:
                print(f"\nDay {day} cleared with ${balance}! Heading up to the next floor...")
                input("Press Enter to continue...")
            day = day + 1
        else:
            print("\n" + "=" * 50)
            print("                  GAME OVER")
            print("=" * 50)
            if balance <= 0:
                print("You are completely broke.")
            else:
                print("You ran out of turns before reaching the quota.")
            print(f"You made it as far as Day {day}.")
            alive = False

    # TODO: add High-Low, play again, and polish


main()
