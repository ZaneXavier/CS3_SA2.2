from game_system import run_puzzle, escape_puzzles
from escape_puzzle import EscapePuzzle

def main():
    while True:
        print("====================================")
        print("   PISAY MYSTERY ESCAPE ROOM")
        print("====================================")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit Game")
        print("====================================")
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                print("Puzzle Progress:")
                for puzzle in escape_puzzles:
                    status = "Solved" if puzzle.get_status() else "Unsolved"
                    print(f"{puzzle.puzzle_name}: {status}")
                print()
            case "2":
                for puzzle in escape_puzzles:
                    if not puzzle.get_status():
                        run_puzzle(puzzle)
                        break
                else:
                    print("All puzzles have been solved!")
                    print()
            case "3":
                print("Incorrect Attempts:")
                for puzzle in escape_puzzles:
                    attempts = puzzle.get_incorrect_attempts()
                    print(f"{puzzle.puzzle_name}: {attempts} incorrect attempts")
                print()
            case "4":
                print("Exiting the game. Goodbye!")
                break
            case _:
                print("Invalid choice. Please try again.")
                print()

if __name__ == "__main__":
    main()