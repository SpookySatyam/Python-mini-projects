
import random

word_bank = [
    ("standup", "Every morning, our fifteen-minute _____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a _____ error."),
    ("debug", "I spent four hours trying to _____ my code. Turns out I was missing comma."),
    ("deploy", "It's Friday at 5pm, definitely the best time to _____ new code."),
    ("bandwidth", "Sorry boss, I can't take on more work. I just don't have the _____."),
    ("meeting", "That ninety-minute _____ could have been an email."),
    ("deadline", "Of course we'll hit the _____, no problem! Well, within a couple of days. Maybe a week."),
    ("backup", "We finally made a _____ of everything, the day after the laptop died."),
    ("server", "I'm getting a 500 error, which means the _____ is down again."),
    ("prototype", "It's just an early _____, so please ignore that clicking anywhere crashes it.")
]

print("~" * 40)
print()
print("...Welcome to Jargon Jumble!")
print("...A Tech-Themed word scramble game")
print()
print("~" * 40)

used = []
x = 1
total_score = 5
score = 0

while x <= total_score:

    print(f"Round-{x}")

    word, hint = random.choice(word_bank)

    while (word, hint) in used:
        word, hint = random.choice(word_bank)

    used.append((word, hint))

    letters = list(word)
    random.shuffle(letters)

    scrambled_word = "".join(letters).upper()

    print(f"Scrambled: {scrambled_word}")

    guess = input(
        "Guess a word or type 'hint' for a hint or 'exit' to exit: "
    ).strip().lower()

    if guess == "exit":
        break

    if guess == "hint":
        print(f"Hint is: {hint}")

        guess = input(
            "Now guess or type 'skip' to skip the word: "
        ).strip().lower()

    if guess == "exit":
        break

    if guess == "skip":
        print(f"Skipped! Correct word is {word}")

    elif guess == word:
        print("Correct!")
        score += 1

    else:
        print(f"Sorry, the word was '{word}'")

    x += 1
    print()

print()
print("~" * 40)
print()

print(f"Final Score: {score}/{x - 1}")

if score == 5:
    print("Flawless! All tests passing, zero bugs.")

elif score == 4:
    print("Near perfect, only one failing test!")

elif score == 3:
    print("Good effort! The code runs, and that's what counts.")

else:
    print("Have you tried turning it off and on again?")
