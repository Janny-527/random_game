import random
number = random.randint(0, 100)
max_attempt = 7
attempt = 0

print("🎲 Guess the number from 0 to 100")
while attempt < max_attempt:
    try:
        guess = int(input(f"Attempt {attempt+1}: Guess the number: "))
        attempt += 1
        if guess == number:
            print("🎉Yuppaa! You guessed it.")
            break
        elif guess < number:
            print("📉 Too low!")
        else:
            print("📈 Too high!")
    except ValueError:
        print("Please enter a valid number")
if attempt == max_attempt and guess != number:
    print(f"Ooops! out of attempt, Number is {number}.") 
