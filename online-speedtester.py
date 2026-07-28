import time
import random

# Sentences for typing test
sentences = [
    "Python is easy to learn",
    "Practice makes a programmer perfect",
    "Typing speed improves with daily practice",
    "Artificial intelligence is changing the world",
    "Programming develops logical thinking skills"
]

print("\n" + "=" * 60)
print("              TYPING SPEED TESTER")
print("=" * 60)

name = input("\nEnter Your Name: ")

print(f"\nWelcome {name}! 😎")

while True:

    print("\nRules:")
    print("1. Type the sentence exactly as shown.")
    print("2. Speed and accuracy will be calculated.")
    print("3. Mistakes will also be displayed.")

    input("\nPress Enter to Start...")

    # Random sentence
    sentence = random.choice(sentences)

    print("\n" + "-" * 60)
    print("Type the following sentence:\n")
    print(f'"{sentence}"')
    print("-" * 60)

    # Start timer
    start_time = time.time()

    # User input
    typed_text = input("\nStart Typing:\n")

    # End timer
    end_time = time.time()

    # Time taken
    time_taken = end_time - start_time

    # Word count
    word_count = len(typed_text.split())

    # WPM Calculation
    wpm = (word_count / time_taken) * 60

    # Accuracy and Mistakes
    correct_chars = 0
    mistakes = 0

    for i in range(min(len(sentence), len(typed_text))):
        if sentence[i] == typed_text[i]:
            correct_chars += 1
        else:
            mistakes += 1

    # Extra characters count as mistakes
    extra_chars = abs(len(sentence) - len(typed_text))
    mistakes += extra_chars

    accuracy = (correct_chars / max(len(sentence), len(typed_text))) * 100

    # Result
    print("\n" + "=" * 60)
    print("                    TEST RESULT")
    print("=" * 60)

    print(f"\nName              : {name}")
    print(f"Original Sentence : {sentence}")
    print(f"Your Typing       : {typed_text}")

    print(f"\nTime Taken        : {round(time_taken, 2)} seconds")
    print(f"Typing Speed      : {round(wpm, 2)} WPM")
    print(f"Accuracy          : {round(accuracy, 2)} %")
    print(f"Mistakes          : {mistakes}")

    # Typing Status
    if typed_text == sentence:
        print("\nTyping Status     : Correct Typing ✅")
    else:
        print("\nTyping Status     : Incorrect Typing ❌")

    # Performance Message
    if accuracy == 100 and wpm >= 40:
        print("\nExcellent Typing Skills! 🔥")
    elif accuracy >= 80:
        print("\nGood Job! Keep Practicing 👍")
    else:
        print("\nNeed More Practice 😅")

    print("\n" + "=" * 60)

    # Repeat option
    choice = input("\nDo you want to try again? (yes/no): ").lower()

    if choice != "yes":
        print("\nThank You For Using Typing Speed Tester 😎")
        break