print("===== GENERAL KNOWLEDGE QUIZ =====")

# Storage
score = 0

# Question 1
answer1 = input("1. What is the capital of France? ").strip().lower()

if answer1 == "paris":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The correct answer is Paris.")

# Question 2
answer2 = input("\n2. Which planet is known as the Red Planet? ").strip().lower()

if answer2 == "mars":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The correct answer is Mars.")

# Question 3
answer3 = input("\n3. What is the largest ocean on Earth? ").strip().lower()

if answer3 == "pacific ocean":
    print("Correct!")
    score += 1
else:
    print("Incorrect! The correct answer is Pacific Ocean.")

# Output
print("\n===== QUIZ COMPLETED =====")
print(f"Your final score is: {score}/3")

if score == 3:
    print("Excellent! You answered all questions correctly.")
else:
    print("Thank you for participating in the quiz.")