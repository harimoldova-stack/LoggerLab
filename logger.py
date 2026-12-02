from datetime import datetime
from enum import Enum
import random


class LogLevel(Enum):
    TRACE = 0
    INFO = 1
    WARN = 2
    ERROR = 3


class Logger:
    # Shared by every Logger instance.
    level = LogLevel.TRACE
    format = "[%t] [%l] %n: %m"

    def __init__(self, logger_name: str):
        self.name = logger_name

    @classmethod
    def set_level(cls, new_level: LogLevel) -> None:
        cls.level = new_level

    @classmethod
    def set_format(cls, new_format: str) -> None:
        cls.format = new_format

    def get_current_time(self) -> str:
        return datetime.now().strftime("%H:%M:%S")

    def get_random_message(self, message_level: LogLevel) -> str:
        messages = {
            LogLevel.TRACE: [
                "Entering operation",
                "Processing next character",
                "Checking current state",
            ],
            LogLevel.INFO: [
                "Operation completed",
                "Everything looks good",
                "Here is your result",
            ],
            LogLevel.WARN: [
                "Unexpected situation detected",
                "Please review this operation",
                "Proceed with caution",
            ],
            LogLevel.ERROR: [
                "Operation failed",
                "Invalid data detected",
                "An error occurred",
            ],
        }
        return random.choice(messages[message_level])

    def log(self, message_level: LogLevel, message: str) -> None:
        # Ignore messages below the configured minimum level.
        if message_level.value < Logger.level.value:
            return

        # Replace tokens in the format template only. Insert the message last
        # so tokens such as %n inside the message remain literal text.
        output = Logger.format
        replacements = {
            "%t": self.get_current_time(),
            "%l": message_level.name,
            "%n": self.name,
            "%r": self.get_random_message(message_level),
        }

        for token, value in replacements.items():
            output = output.replace(token, value)

        output = output.replace("%m", message)
        print(output)

    def trace(self, message: str) -> None:
        self.log(LogLevel.TRACE, message)

    def info(self, message: str) -> None:
        self.log(LogLevel.INFO, message)

    def warn(self, message: str) -> None:
        self.log(LogLevel.WARN, message)

    def error(self, message: str) -> None:
        self.log(LogLevel.ERROR, message)


if __name__ == "__main__":
    # Simple Task 1 demonstration.
    logger = Logger("Parentheses")
    logger.trace("Starting validation")
    logger.info("Program started")
    logger.warn("Suspicious input")
    logger.error("Invalid input")

    # Demonstrate that placeholders inside the message are not modified.
    logger.info("The placeholder %n should remain unchanged")
