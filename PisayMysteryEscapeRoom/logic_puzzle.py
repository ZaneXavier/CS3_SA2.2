from escape_puzzle import EscapePuzzle


class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", 15)

    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print()
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print()
        print("What is the original security code?")

    def check_answer(self, user_answer):
        user_answer = user_answer.replace(" ", "")
        try:
            user_answer = int(user_answer)
        except ValueError:
            print("Invalid input. Answer must be an integer.")
            self.record_attempt()
        while isinstance(user_answer, int) == False:
            user_answer = input()
            user_answer = user_answer.replace(" ", "")
            try:
                user_answer = int(user_answer)
            except ValueError:
                print("Invalid input. Answer must be an integer.")
                self.record_attempt()
        if user_answer == self.__answer:
            self.__solved = True
        else:
            self.record_attempt()