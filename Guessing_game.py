
import random

magic_number = random.randint(1, 100)

while True:
    guess = int(input("Zgadnij liczbę, mordzia\n"))

    if guess == magic_number:
        print(f"nieźle, to było faktycznie {magic_number}")
        break
    elif guess < magic_number:
        print("celuj wyżej")
        continue
    elif guess > magic_number:
        print("celuj niżej")
        continue

