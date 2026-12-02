from logger import Logger, LogLevel


class ParenthesesValidator:
    def __init__(self):
        self.logger = Logger("Parentheses")

    def is_valid(self, input_text):
        balance = 0

        for position, character in enumerate(input_text):

            if character == "(":
                balance += 1
                self.logger.trace(
                    f"Found opening parenthesis at position {position}"
                )

            elif character == ")":

                if balance == 0:
                    self.logger.warn(
                        f"Closing parenthesis without an opening one at position {position}"
                    )

                    self.logger.error(
                        f"Invalid string: {input_text} - unmatched closing parenthesis."
                    )

                    self.logger.info("Validation result: false")
                    return False

                balance -= 1

                self.logger.info("Found a matching pair.")

        result = balance == 0

        if not result:
            self.logger.error(
                f"Invalid string: {input_text} - unmatched opening parenthesis."
            )

        self.logger.info(
            f"Validation result: {str(result).lower()}"
        )

        return result


if __name__ == "__main__":

    # Configure the logger from Task 1
    Logger.set_level(LogLevel.TRACE)
    Logger.set_format("[%t] [%l] %n: %m")

    # Create the validator
    validator = ParenthesesValidator()

    # Required test cases
    test_cases = [
        "()",
        ")((()))",
        "(",
        "(())((()())())"
    ]

    print("===== PARENTHESES VALIDATION =====")

    for test in test_cases:
        print(f"\nTesting: {test}")

        result = validator.is_valid(test)

        print(f"Returned value: {str(result).lower()}")