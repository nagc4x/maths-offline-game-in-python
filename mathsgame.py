import random

def generate_question(difficulty):
    if difficulty == "easy":
        # 1 or 2 digit numbers
        num1 = random.randint(1, 99)
        num2 = random.randint(1, 99)

    elif difficulty == "medium":
        # 2 or 3 digit numbers
        num1 = random.randint(10, 999)
        num2 = random.randint(10, 999)

    elif difficulty == "hard":
        # 3 or 4 digit numbers
        num1 = random.randint(100, 9999)
        num2 = random.randint(100, 9999)

    operation = random.choice(["+", "-"])

    if operation == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2

    question = f"{num1} {operation} {num2}"
    return question, answer


def math_game():
    print("=" * 40)
    print("🎮 WELCOME TO THE MATH CHALLENGE! 🎮")
    print("=" * 40)

    # Select difficulty
    while True:
        difficulty = input(
            "\nChoose difficulty (easy / medium / hard): "
        ).lower()

        if difficulty in ["easy", "medium", "hard"]:
            break
        else:
            print("❌ Invalid choice! Please choose easy, medium, or hard.")

    print(f"\n🔥 You selected {difficulty.upper()} mode!")
    print("You will be asked 5 questions.\n")

    score = 0
    results = []

    for i in range(1, 6):
        question, correct_answer = generate_question(difficulty)

        print(f"Question {i}: {question}")

        while True:
            try:
                user_answer = int(input("Your answer: "))
                break
            except ValueError:
                print("⚠ Please enter a valid number.")

        if user_answer == correct_answer:
            print("✅ Correct!\n")
            score += 1
            results.append(True)
        else:
            print(f"❌ Wrong! Correct answer was {correct_answer}\n")
            results.append(False)

    # Results
    print("=" * 40)
    print("📊 QUIZ RESULTS")
    print("=" * 40)

    print(f"Score: {score}/5")

    percentage = (score / 5) * 100
    print(f"Percentage: {percentage:.0f}%")

    if score == 5:
        print("🏆 Perfect Score! Math Master!")
    elif score >= 4:
        print("🌟 Great Job!")
    elif score >= 2:
        print("👍 Good effort!")
    else:
        print("💪 Keep practicing!")

    print("\nQuestion Summary:")
    for i, result in enumerate(results, start=1):
        status = "✅ Correct" if result else "❌ Wrong"
        print(f"Question {i}: {status}")

    print("\n🎉 Thanks for playing!")


# Start the game
math_game()