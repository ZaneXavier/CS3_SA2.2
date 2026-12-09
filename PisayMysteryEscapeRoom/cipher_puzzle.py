from escape_puzzle import EscapePuzzle


class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print()
        print("Decode the encrypted message:")
        print("QJTBZ")
        print()
        print("Hint: Move each letter one position backward in the alphabet.")

    def check_answer(user_answer):
        user_answer = user_answer.replace(" ", "")
        user_answer = user_answer.upper()
        if user_answer == user_answer:
            self.mark_solved()
        else:
            self.record_attempt()
            

        