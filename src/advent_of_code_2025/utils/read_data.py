"""Read AoC data from file"""

from pathlib import Path


class InvalidDayError(Exception):
    def __init__(self, day: int):
        super().__init__(f"Invalid day: {day}. Day must be between 1 and 25.")


def read_data(day: int, test: bool = False) -> str:
    """Read data from file

    Args:
        day (int): Day of the month (1-25)
        test (bool): Whether to read test data or real data

    Returns:
        str: The content of the data file

    Raises:
        InvalidDayError: If day is not between 1 and 25
    """
    if day < 1 or day > 25:
        raise InvalidDayError(day)

    path = (
        Path(__file__)
        .parents[2]
        .joinpath("data", f"day{day}", "test.txt" if test else "data.txt")
    )

    with path.open("r", encoding="utf-8") as file:
        return file.read()
