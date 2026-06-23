# This is just one line
""" THIS IS
MULTIPLE
LINES
"""

import random
import sys

MOVES = ["rock", "paper", "scissors"]

BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

WIDTH = 52

LEARNING_THRESHOLD = 3

def decide_winner(player_move: str, computer_move: str) -> str:
    if player_move == computer_move:
        return "tie"
    if BEATS[player_move] == computer_move:
        return "player"
    return "computer"

def random_computer_move() -> str:
    return random.choice(MOVES)

def count_moves(history: list) -> dict:
    counts = {move: 0 for move in MOVES}
    for played_move in history:
        counts[played_move] = counts.get(played_move, 0) + 1
    return counts

def smart_computer_move(history: list) -> str:
    counts = count_moves(history)
    most_common_move = max(counts, key=counts.get)
    for move, beaten_move in BEATS.items():
        if beaten_move == most_common_move:
            return move
    return random_computer_move()

def get_computer_move(history: list) -> str:
    if len(history) < LEARNING_THRESHOLD:
        return random_computer_move()
    return smart_computer_move(history)

def divider(char: str = "-"):
    print(char * WIDTH)

def header(title: str):
    divider("=")
    print(f"    {title}")
    divider("=")

EMOJI = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}

def show_round_result(player_move: str, computer_move: str, result: str):
    print(f"\n  You chose:  {EMOJI[player_move]}    {player_move}")
    print(f"    Computer chose: {EMOJI[computer_move]}  {computer_move}")
    divider()
    if result == "tie":
        print(" 🪢 It's a tie!")
    elif result == "player":
        print(" 🧑🏿 You win this round!")
    else:
        print(" 👾 Computer wins this round!")
    print()

def show_scoreboard(wins: int, losses: int, ties: int, streak: int, history: list):
    print(f"    Score → You: {wins} Computer: {losses}  Ties: {ties}")
    if streak >= 2:
        print(f"   ❤️‍🔥 You're on a {streak}-win streak!")
    total = len(history)
    print(f"Rounds played: {total}")
    print()

SHORTCUTS = {"r": "rock", "p": "paper", "s": "scissors"}

def parse_player_move(raw_value: str) -> str | None:
    cleaned = raw_value.strip().lower()
    if cleaned in MOVES:
        return cleaned
    if cleaned in SHORTCUTS:
        return SHORTCUTS[cleaned]
    return None

def play():
    header("👊🏿🤚🏿✌🏿 Rock Paper Scissors")
    print(" Type: rock / paper / scissors (or r / p / s)")
    print(f"    After {LEARNING_THRESHOLD} rounds, the computer starts")
    print(" learning your habits. Type 'explain' anytime for")
    print(" Python notes or 'quit' to stop.\n")

    history = []
    wins = losses = ties = 0
    streak = 0
    
    while True:
        show_scoreboard(wins, losses, ties, streak, history)
        raw_value = input(" Your move: ").strip()

        if raw_value.lower() == "quit":
            break

        player_move = parse_player_move(raw_value)
        if player_move is None:
            print(" ⚠️ Please type rock, paper, scissors (or r/p/s).\n")
            continue

        computer_move = get_computer_move(history)
        if len(history) < LEARNING_THRESHOLD:
            mode_used = "easy mode (random)"
        else:
            mode_used = "learning mode (studying your habits)"
        
        result = decide_winner(player_move, computer_move)
        show_round_result(player_move, computer_move, result)
        
        if result == "player":
            wins += 1
            streak += 1
        elif result == "computer":
            losses += 1
            streak = 0
        else:
            ties += 1
            streak += 0
        
        history.append(player_move)
        
        if len(history) == LEARNING_THRESHOLD:
            print(f"    🧠 The computer is learning now.")
    
    print()
    header("📊 FINAL SCORE")
    show_scoreboard(wins, losses, ties, streak, history)
    if history:
        counts = count_moves(history)
        favorite = max(counts, key=counts.get)
        print(f"    Your most-played move was: {EMOJI[favorite]}    {favorite}")
    if wins > losses:
        print(" 🏅 You beat the computer overall!\n")
    elif wins < losses:
        print(" 👾 The computer figured you out this time.\n")
    else:
        print(" 🪢 It's a draw overall!\n")

def run_tests():
    header("🧪   RUNNING SELF-TESTS")

    passed = 0
    failed = 0

    def check(label: str, result, expected):
        nonlocal passed, failed
        if result == expected:
            print(f"    ✅ Pass {label}")
            passed += 1
        else:
            print(f"    ❌ Fail {label} (got {result}, expected {expected})")
            failed += 1
    
    check("decide_winner: r v s -> player", decide_winner("rock", "scissors"), "player")
    check("decide_winner: r v p -> computer", decide_winner("rock", "paper"), "computer")
    check("decide_winner: p v p -> tie", decide_winner("paper", "paper"), "tie")

    history = ["rock", "rock", "paper", "rock", "scissors"]
    counts = count_moves(history)
    check("count_moves: rock", counts["rock"], 3)
    check("count_moves: paper", counts["paper"], 1)
    check("count_moves: scissors", counts["scissors"], 1)

    counts_empty = count_moves([])
    check("count_moves: all zero", counts_empty,{"rock": 0, "paper": 0, "scissors": 0})

    rock_heavy = ["rock", "rock", "rock", "paper", "scissors"]
    check("smart_computer_move: rock", smart_computer_move(rock_heavy), "paper")
    
    paper_heavy = ["paper", "paper", "paper", "rock"]
    check("smart_computer_move: paper", smart_computer_move(paper_heavy), "scissors")
    
    scissors_heavy = ["scissors", "scissors", "paper"]
    check("smart_computer_move: scissors", smart_computer_move(scissors_heavy), "rock")

    short_history = ["rock"]
    move = get_computer_move(short_history)
    check("get_computer_move: returns move", move in MOVES, True)

    check("parse_player_move: full word", parse_player_move("rock"), "rock")
    check("parse_player_move: shortcut letter", parse_player_move("p"), "paper")
    check("parse_player_move: uppercase input", parse_player_move("SCISSORS"), "scissors")
    check("parse_player_move: extra spaces", parse_player_move(" rock "), "rock")
    check("parse_player_move: invalid input", parse_player_move("lizard"), None)

    header(f"   Results: {passed} passed, {failed} failed")
    if failed == 0:
        print(" 🎉 All tests passed!\n")
    else:
        print(f"    ⚠️ {failed} test(s) failed. Check output above.\n")

if __name__ == "__main__":
    if "--test" in sys.argv:
        run_tests()
    else:
        play()