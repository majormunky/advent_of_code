import itertools
import os
from typing import Callable

import common


def validate_number_part2(num: int) -> bool:
    num_str = str(num)
    # print(f"Checking: {num_str}")

    # weed out 1 digit numbers
    if len(num_str) == 1:
        return True

    for i in range(0, len(num_str)):
        if i == 0:
            # check if all digits are the same
            num_set = set(list(num_str))
            if len(num_set) == 1:
                return False
        elif i == 1:
            # this is checked when i is 0
            continue
        else:
            check = num_str[:i]
            haystack = num_str[i:]
            # print(check, haystack)

            # check for 11 or 2222
            if check == haystack:
                return False

            # check for things like 121212
            size_diff = len(haystack) - len(check)
            if size_diff < 0:
                # we can stop checking
                break

            if len(haystack) % len(check) == 0:
                # print("We can fit the check in the rest")
                max_size = len(haystack)
                chunk_size = len(check)

                # take our chunk size, and split the haystack into that sized items
                # then turn that into a set, and see if we have one item
                # if so, we have a repeating string

                parts = list(itertools.batched(haystack, chunk_size))

                # if we only have one item in our parts list, it means we are checking one half with the other
                # we already did that check, so we can continue here
                if len(parts) == 1:
                    continue

                # print("List: ", parts)
                parts_check = set(parts)
                # print("Set: ", parts_check)
                # if we have one item in our set, it means we have repeating set
                if len(parts_check) == 1:
                    # check if that matches what we have
                    parts_check_str = list(parts_check)
                    parts_check_str = list(parts_check_str[0])

                    if "".join(parts_check_str) == check:
                        return False

    return True


def validate_number(num: int) -> bool:
    num_str = str(num)

    # any ID which is made only of some sequence of digits repeated twice
    if len(num_str) % 2 == 0:
        half_size = len(num_str) // 2
        if num_str[:half_size] == num_str[half_size:]:
            return False

    return True


def test_range(first: str, last: str, test_func: Callable[[int], bool]) -> int:
    first_num = int(first)
    last_num = int(last) + 1
    score = 0

    for i in range(first_num, last_num):
        valid = test_func(i)
        if not valid:
            # print(f"Failed {i}")
            score += i

    return score


def part1():
    test_input = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
    TEST_LINES = test_input.split(",")
    file_lines = common.get_file_contents(os.path.join(common.DATA_DIR, "day02.txt"))

    lines = file_lines[0].split(",")
    answer = 0
    for line in lines:
        first, last = line.split("-")
        range_answer = test_range(first, last, validate_number)
        answer += range_answer
    print(f"Part 1: {answer}")


def part2():
    test_input = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
    TEST_LINES = test_input.split(",")

    file_lines = common.get_file_contents(os.path.join(common.DATA_DIR, "day02.txt"))

    lines = file_lines[0].split(",")

    answer = 0
    for line in lines:
        first, last = line.split("-")
        range_answer = test_range(first, last, validate_number_part2)
        answer += range_answer

    print(f"Part 2: {answer}")


def test_part2():
    result = test_range("824824821", "824824827", validate_number_part2)
    print(f"Test Result: {result}")


if __name__ == "__main__":
    part1()
    part2()
