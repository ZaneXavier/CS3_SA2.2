from logic_puzzle import LogicPuzzle
from cipher_puzzle import CipherPuzzle
from code_vault import CodeVault

escape_puzzles = [CipherPuzzle(), LogicPuzzle(), CodeVault()]

def run_puzzle(puzzle):
  puzzle.display_puzzle()
  user_answer = input("Enter an Answer: ")
  print()
  if puzzle.check_answer(user_answer):
    print("Success")
    print()
  else:
    print("Incorrect")
    print()