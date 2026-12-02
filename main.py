from enum import Enum
from datetime import datetime


class LogLevel(Enum):
    TRACE = 1
    INFO = 2
    WARN = 3
    ERROR = 4


class Logger:
    level = LogLevel.INFO
    format = "[%t] [%l] %n: %m"

    def __init__(self, name):
        self.name = name

    @classmethod
    def set_level(cls, new_level):
        cls.level = new_level

    @classmethod
    def set_format(cls, new_format):
        cls.format = new_format

    def log(self, msg_level, message):
        if msg_level.value < Logger.level.value:
            return

        current_time = datetime.now().strftime("%H:%M:%S")

        output = Logger.format
        output = output.replace("%t", current_time)
        output = output.replace("%l", msg_level.name)
        output = output.replace("%n", self.name)
        output = output.replace("%m", message)

        print(output)


# Test the Logger
logger = Logger("Parentheses")

logger.log(LogLevel.TRACE, "Starting validation")
logger.log(LogLevel.INFO, "Program started")
logger.log(LogLevel.WARN, "Suspicious input")
logger.log(LogLevel.ERROR, "Invalid input")
class ParenthesesValidator:

    def is_valid(self, input_string):
        balance = 0

        for character in input_string:
            if character == "(":
                balance += 1

            elif character == ")":
                balance -= 1

            if balance < 0:
                return False

        return balance == 0

validator = ParenthesesValidator()

print(validator.is_valid("()"))
print(validator.is_valid("(())"))
print(validator.is_valid("(()"))
print(validator.is_valid("())"))