import time
import os
import json

# ── File to store users ──
USER_FILE = "users.json"

def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=2)

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def slow_print(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# ─────────────────────────────────────────
#              QUESTIONS
# ─────────────────────────────────────────
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A) London", "B) Berlin", "C) Paris", "D) Rome"],
        "answer": "c",
        "explanation": "Paris is the capital of France, also known as the 'City of Light'."
    },
    {
        "question": "How many planets are in our Solar System?",
        "options": ["A) 7", "B) 8", "C) 9", "D) 10"],
        "answer": "b",
        "explanation": "Pluto was removed in 2006, leaving 8 official planets."
    },
    {
        "question": "Which is the largest ocean on Earth?",
        "options": ["A) Atlantic", "B) Indian", "C) Arctic", "D) Pacific"],
        "answer": "d",
        "explanation": "The Pacific Ocean covers about 46% of Earth's water surface."
    },
    {
        "question": "How many bones are in the adult human body?",
        "options": ["A) 196", "B) 206", "C) 216", "D) 226"],
        "answer": "b",
        "explanation": "An adult human body has exactly 206 bones."
    },
    {
        "question": "What is the speed of light?",
        "options": ["A) 200,000 km/s", "B) 250,000 km/s", "C) 300,000 km/s", "D) 350,000 km/s"],
        "answer": "c",
        "explanation": "Light travels at approximately 299,792 km/s."
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Venus", "B) Jupiter", "C) Saturn", "D) Mars"],
        "answer": "d",
        "explanation": "Mars is called the Red Planet due to iron oxide on its surface."
    },
    {
        "question": "Who invented the telephone?",
        "options": ["A) Edison", "B) Tesla", "C) Bell", "D) Newton"],
        "answer": "c",
        "explanation": "Alexander Graham Bell invented the telephone in 1876."
    }
]

# ─────────────────────────────────────────
#              BANNER
# ─────────────────────────────────────────
def show_banner(subtitle=""):
    clear()
    print("╔" + "═" * 48 + "╗")
    print("║" + "     🧠  GENERAL KNOWLEDGE QUIZ  🧠     ".center(48) + "║")
    print("╠" + "═" * 48 + "╣")
    if subtitle:
        print("║" + subtitle.center(48) + "║")
        print("╚" + "═" * 50 + "╝")
    else:
        print("╚" + "═" * 48 + "╝")
    print()

# ─────────────────────────────────────────
#           SIGNUP / LOGIN
# ─────────────────────────────────────────
def signup(users):
    show_banner("  📝  CREATE ACCOUNT")
    print("  Fill in the details below:\n")

    while True:
        username = input("  👤 Choose a username : ").strip()
        if not username:
            print("  ⚠️  Username cannot be empty!\n")
        elif username in users:
            print("  ⚠️  Username already taken! Try another.\n")
        else:
            break

    while True:
        password = input("  🔒 Choose a password  : ").strip()
        if len(password) < 4:
            print("  ⚠️  Password must be at least 4 characters!\n")
        else:
            break

    confirm = input("  🔒 Confirm password   : ").strip()
    if password != confirm:
        print("\n  ❌ Passwords do not match! Try again.")
        time.sleep(1.5)
        return signup(users)

    users[username] = {
        "password": password,
        "high_score": 0,
        "games_played": 0
    }
    save_users(users)

    print()
    slow_print(f"  ✅ Account created! Welcome, {username}!", 0.04)
    time.sleep(1.2)
    return username, users

def login(users):
    show_banner("  🔐  LOGIN")
    print("  Enter your credentials:\n")

    username = input("  👤 Username : ").strip()
    password = input("  🔒 Password : ").strip()

    if username in users and users[username]["password"] == password:
        print()
        slow_print(f"  ✅ Login successful! Welcome back, {username}!", 0.04)
        time.sleep(1.2)
        return username, users
    else:
        print("\n  ❌ Invalid username or password!")
        time.sleep(1.5)
        return None, users

def auth_menu():
    users = load_users()
    while True:
        show_banner("  Your Personal Quiz Portal")
        print("  ")
        print("    1️⃣   Login             ")
        print("     2️⃣   Sign Up           ")
        print("     3️⃣   Exit              ")
        print("  ")
        print()
        choice = input("  👉 Choose (1/2/3): ").strip()

        if choice == "1":
            username, users = login(users)
            if username:
                return username, users
        elif choice == "2":
            username, users = signup(users)
            return username, users
        elif choice == "3":
            clear()
            slow_print("\n  Goodbye! See you next time 👋\n", 0.04)
            exit()
        else:
            print("  ⚠️  Invalid choice!")
            time.sleep(1)

# ─────────────────────────────────────────
#              QUIZ LOGIC
# ─────────────────────────────────────────
def show_progress(current, total, score):
    filled = int((current / total) * 24)
    bar = "█" * filled + "░" * (24 - filled)
    print(f"  [{bar}]  Q{current}/{total}  |  ⭐ Score: {score}")
    print()

def ask_question(q_num, q_data, score, total):
    clear()
    show_progress(q_num - 1, total, score)
    print(f"  ❓ Question {q_num}: {q_data['question']}")
    print()
    for opt in q_data['options']:
        print(f"       {opt}")
    print()

    while True:
        ans = input("  👉 Your answer (a/b/c/d): ").strip().lower()
        if ans in ['a', 'b', 'c', 'd']:
            break
        print("  ⚠️  Please enter only a, b, c or d!\n")

    print()
    if ans == q_data['answer']:
        slow_print("  ✅ CORRECT! +1 point!", 0.04)
        score += 1
    else:
        correct = q_data['answer'].upper()
        slow_print(f"  ❌ Wrong! Correct answer was: {correct}", 0.04)

    print(f"  💡 {q_data['explanation']}")
    print()
    input("  ⏎  Press Enter for next question...")
    return score

def show_result(score, total, username, users):
    clear()
    percentage = (score / total) * 100
    is_new_high = score > users[username]["high_score"]

    if is_new_high:
        users[username]["high_score"] = score
    users[username]["games_played"] += 1
    save_users(users)

    print("╔" + "═" * 48 + "╗")
    print("║" + "        🏁  QUIZ COMPLETED!  🏁        ".center(48) + "║")
    print("╚" + "═" * 48 + "╝")
    print()
    slow_print(f"  👤 Player     : {username}", 0.02)
    slow_print(f"  ✅ Correct    : {score}", 0.02)
    slow_print(f"  ❌ Wrong      : {total - score}", 0.02)
    slow_print(f"  🎯 Final Score: {score}/{total}", 0.02)
    slow_print(f"  📊 Percentage : {percentage:.0f}%", 0.02)
    slow_print(f"  🏆 High Score : {users[username]['high_score']}/{total}", 0.02)
    slow_print(f"  🎮 Games Played: {users[username]['games_played']}", 0.02)

    if is_new_high:
        print()
        slow_print("  🎉 NEW HIGH SCORE! Congratulations!", 0.04)

    print()
    print("  " + "─" * 44)
    if score == total:
        slow_print("  🏆 PERFECT SCORE! You're a genius!", 0.04)
    elif percentage >= 80:
        slow_print("  🥇 Excellent! Outstanding performance!", 0.04)
    elif percentage >= 60:
        slow_print("  🥈 Good job! Keep it up!", 0.04)
    elif percentage >= 40:
        slow_print("  📚 Not bad! Study more and try again.", 0.04)
    else:
        slow_print("  💪 Keep practicing! You'll do better!", 0.04)
    print("  " + "─" * 44)
    print()
    return users

# ─────────────────────────────────────────
#              MAIN MENU
# ─────────────────────────────────────────
def main_menu(username, users):
    while True:
        show_banner(f"  Welcome, {username}!")
        print("  ┌─────────────────────────────────┐")
        print("  │   1️⃣   Start Quiz               │")
        print(f"  │   🏆   Your High Score : {str(users[username]['high_score']).ljust(2)} / {len(questions)}  │")
        print(f"  │   🎮   Games Played    : {str(users[username]['games_played']).ljust(8)}│")
        print("  │   2️⃣   Logout                   │")
        print("  │   3️⃣   Exit                     │")
        print("  └─────────────────────────────────┘")
        print()
        choice = input("  👉 Choose (1/2/3): ").strip()

        if choice == "1":
            score = 0
            for i, q in enumerate(questions, 1):
                score = ask_question(i, q, score, len(questions))
            users = show_result(score, len(questions), username, users)
            input("  ⏎  Press Enter to go back to menu...")

        elif choice == "2":
            slow_print(f"\n  Logged out successfully. Bye {username}!", 0.03)
            time.sleep(1)
            return

        elif choice == "3":
            clear()
            slow_print("\n  Thanks for playing! Goodbye 👋\n", 0.04)
            exit()
        else:
            print("  ⚠️  Invalid choice!")
            time.sleep(1)

# ─────────────────────────────────────────
#              RUN
# ─────────────────────────────────────────
while True:
    username, users = auth_menu()
    main_menu(username, users)