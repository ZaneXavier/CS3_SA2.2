import abc
from abc import ABC, abstractmethod

class EscapePuzzle(ABC):
    def __init__(self, puzzle_name, answer):
        self.puzzle_name = puzzle_name
        self.__answer = answer
        self.__solved = False
        self.__attempts = 0
        
    def get_status(self):
        return self.__solved
    def get_attempts(self):
        return self.__attempts
    def is_correct(self, answer):
        return self.__answer == answer
    def mark_solved(self):
        self.__solved = True
    def record_attempt(self):
        self.__attempts += 1
    def is_locked_out(self):
        return self.__attempts >= 3 and not self.get_status()

    @abstractmethod
    def display_puzzle():
        pass

    @abstractmethod
    def check_answer(user_answer):
        pass
