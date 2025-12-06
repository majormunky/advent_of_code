import os

import common

TEST_LINES = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]
DEBUG = True


class Dial:
    def __init__(self, initial: int = 50):
        self.pos: int = initial
        self.answer: int = 0
        self.debug: bool = False

    def turn(self, direction: str, amount: int):
        if direction == "L":
            self.turn_left(amount)
        elif direction == "R":
            self.turn_right(amount)

        if self.pos == 0:
            self.print("Dial ended on 0, adding point")
            self.add_to_answer(1)

        self.print_stats()

    def turn_left(self, amount: int):
        self.print(f"Turning left {amount} from {self.pos}")
        # if we turn more than a dial, spin full turns
        while amount >= 100:
            # spin dial one full turn
            amount -= 100
            # each turn will pass 0, give us a point
            self.print(f" -- Turned dial one full turn: {amount}")
            self.add_to_answer(1)

        old_pos = self.pos

        # at this point we have at most a full dial turn
        self.pos -= amount
        self.print(f"Turned dial by {amount}, it is now {self.pos}")

        # after we have moved our dial, is it below 0 (or, did it turn to 99)
        if self.pos < 0:
            # if we started our turn at 0, having a negative position does not mean
            # we crossed 0, so only add a point if we were above 0
            if old_pos != 0:
                # we did, add 100 to our position, and add a point
                self.add_to_answer(1)

            self.print(f"Dial pos is below 0, fixing: {self.pos}")
            self.pos += 100
            self.print(f"Dial has been fixed: {self.pos}")

    def turn_right(self, amount: int):
        self.print(f"Turning right {amount} from {self.pos}")
        while amount >= 100:
            amount -= 100
            self.print(f" -- Turned dial one full turn: {amount}")
            self.add_to_answer(1)
        self.pos += amount
        self.print(f"Turned dial by {amount}, it is now {self.pos}")
        if self.pos > 99:
            self.print(f"Dial pos is above 99, fixing: {self.pos}")
            self.pos -= 100
            self.print(f"Dial has been fixed: {self.pos}")
            # we only want to add a point if we crossed 0, if we land on that, it gets handled else where
            if self.pos != 0:
                self.add_to_answer(1)

    def add_to_answer(self, amount: int):
        self.answer += amount
        # print(f"Amount: {self.answer}")

    def print_stats(self):
        self.print(f"Dial Pos: {self.pos}")
        self.print(f"Answer: {self.answer}")
        self.print("-------------")

    def print(self, text: str):
        if self.debug:
            print(text)


"""
    50 - 68 = -18
    50 + (100 - 68)

    self.pos + (100 - amount)

    82 - 50 = 32



    answer: 82

"""


def part01():
    dial_pos = 50

    lines = common.get_file_contents(os.path.join(common.DATA_DIR, "day01_part01.txt"))
    answer = 0

    for turn in lines:
        direction = turn[0]
        amount = int(turn[1:])

        if direction == "L":
            dial_pos -= amount
            if dial_pos < 0:
                dial_pos = dial_pos % 100
        else:
            dial_pos += amount
            if dial_pos > 99:
                dial_pos = dial_pos % 100

        if dial_pos == 0:
            answer += 1

    print(f"Part 1: {answer}")


def part02():
    dial = Dial()

    lines = common.get_file_contents(os.path.join(common.DATA_DIR, "day01_part01.txt"))

    dial.print_stats()
    for turn in lines:
        direction = turn[0]
        amount = int(turn[1:])
        dial.turn(direction, amount)

    print(f"Part 2: {dial.answer}")


def debug_print(line: str):
    if DEBUG:
        print(line)


def main():
    part01()
    part02()


if __name__ == "__main__":
    main()
