from escape_puzzle import EscapePuzzle


class CodeVault(EscapePuzzle):
    def __init__(self):
      super().__init__("Final Security Lock", 5152)

    def display_puzzle(self):
      print("===== FINAL SECURITY LOCK =====")
      print()
      print("Combine the following clues:")
      print()
      print("1. Number of letters in the decoded")
      print("   message from Puzzle 1.")
      print()
      print("2. Original security code from Puzzle 2.")
      print()
      print("3. Number of puzzles before this vault.")
      print()
      print("Enter the final four-digit code.")
      print()

    def check_answer(user_answer):
        if self.is_locked_out():
          print("Locked Out")
          user_answer.replace(" ", "")
          if len(user_answer) == 4:
            if user_answer.isdigit():
              if user_answer == self.__answer:
                self.mark_solved
                return True
                
          else:
            self.record_attempt
            return False