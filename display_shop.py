"""A command-line display shop driven by a text command file."""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

from logger import LogLevel, Logger


@dataclass(frozen=True)
class Display:
    model: str
    width: int
    height: int
    ppi: float

    def __str__(self) -> str:
        return f"{self.model} ({self.width}x{self.height}, {self.ppi:g} PPI)"


class DisplayManager:
    """Stores manager names and the displays assigned to each manager."""

    def __init__(self, logger: Logger | None = None) -> None:
        self.logger = logger or Logger("DisplayShop")
        self.managers: dict[str, list[str]] = {}
        self.displays: dict[str, Display] = {}

    def add_manager(self, name: str) -> None:
        if name in self.managers:
            raise ValueError(f"manager '{name}' already exists")
        self.managers[name] = []
        self.logger.info(f"Manager {name} created")

    def add_display(self, display: Display) -> None:
        if display.model in self.displays:
            raise ValueError(f"display '{display.model}' already exists")
        self.displays[display.model] = display
        self.logger.info(f"Display {display} added")

    def assign(self, model: str, manager: str) -> None:
        if manager not in self.managers:
            raise ValueError(f"manager '{manager}' does not exist")
        if model not in self.displays:
            raise ValueError(f"display '{model}' does not exist")
        if model in self.managers[manager]:
            raise ValueError(f"display '{model}' is already assigned to {manager}")
        self.managers[manager].append(model)
        self.logger.info(f"{model} assigned to {manager}")

    def compare(self, first_model: str, second_model: str) -> str:
        first = self._get_display(first_model)
        second = self._get_display(second_model)
        if first.ppi > second.ppi:
            result = f"{first.model} has higher PPI than {second.model}"
        elif first.ppi < second.ppi:
            result = f"{first.model} has lower PPI than {second.model}"
        else:
            result = f"{first.model} and {second.model} have equal PPI"
        self.logger.info(result)
        return result

    def assist(self, manager: str) -> list[Display]:
        if manager not in self.managers:
            raise ValueError(f"manager '{manager}' does not exist")
        assigned = [self.displays[model] for model in self.managers[manager]]
        if assigned:
            self.logger.info(f"Displays assigned to {manager}: " + ", ".join(map(str, assigned)))
        else:
            self.logger.info(f"No displays assigned to {manager}")
        return assigned

    def buy(self, model: str, manager: str) -> Display:
        if manager not in self.managers:
            raise ValueError(f"manager '{manager}' does not exist")
        if model not in self.displays:
            raise ValueError(f"display '{model}' does not exist")
        if model not in self.managers[manager]:
            raise ValueError(f"display '{model}' is not assigned to {manager}")
        display = self.displays.pop(model)
        for assignments in self.managers.values():
            if model in assignments:
                assignments.remove(model)
        self.logger.info(f"{display} sold by {manager}")
        return display

    def _get_display(self, model: str) -> Display:
        try:
            return self.displays[model]
        except KeyError:
            raise ValueError(f"display '{model}' does not exist") from None


class CommandReader:
    """Parse and execute commands from a file, reporting errors by line."""

    COMMAND_ARGUMENTS = {
        "MANAGER": 1,
        "DISPLAY": 4,
        "ASSIGN": 2,
        "COMPARE": 2,
        "ASSIST": 1,
        "BUY": 2,
    }

    def __init__(self, shop: DisplayManager, logger: Logger | None = None) -> None:
        self.shop = shop
        self.logger = logger or shop.logger

    def process_file(self, filename: str | Path) -> None:
        with Path(filename).open("r", encoding="utf-8") as command_file:
            for line_number, raw_line in enumerate(command_file, start=1):
                line = raw_line.split("#", 1)[0].strip()
                if not line:
                    continue
                try:
                    self.process_command(line)
                except (ValueError, OverflowError) as error:
                    self.logger.log(LogLevel.ERROR, f"Line {line_number}: {error}")

    def process_command(self, line: str) -> None:
        parts = line.split()
        command, *arguments = parts
        if command not in self.COMMAND_ARGUMENTS:
            raise ValueError(f"unknown command '{command}'")
        expected = self.COMMAND_ARGUMENTS[command]
        if len(arguments) != expected:
            raise ValueError(f"{command} expects {expected} argument(s), got {len(arguments)}")

        if command == "MANAGER":
            self.shop.add_manager(arguments[0])
        elif command == "DISPLAY":
            model, width_text, height_text, ppi_text = arguments
            width, height, ppi = int(width_text), int(height_text), float(ppi_text)
            if width <= 0 or height <= 0 or ppi <= 0:
                raise ValueError("display width, height, and PPI must be positive")
            self.shop.add_display(Display(model, width, height, ppi))
        elif command == "ASSIGN":
            self.shop.assign(*arguments)
        elif command == "COMPARE":
            self.shop.compare(*arguments)
        elif command == "ASSIST":
            self.shop.assist(arguments[0])
        elif command == "BUY":
            self.shop.buy(*arguments)


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    if len(arguments) != 1:
        print(f"Usage: {Path(sys.argv[0]).name} <command-file>", file=sys.stderr)
        return 2
    logger = Logger("DisplayShop")
    shop = DisplayManager(logger)
    try:
        CommandReader(shop, logger).process_file(arguments[0])
    except OSError as error:
        logger.log(LogLevel.ERROR, str(error))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
