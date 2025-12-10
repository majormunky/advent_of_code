import os

import common


def eval_line(line: str) -> int:
    highest = 0
    highest_index = None
    line_len = len(line)
    answer = ""
    for index, char in enumerate(line):
        # print(char)
        # we want to check up until the second to last character
        if index == line_len - 1:
            # print("Got too far, there should only be one character left")
            continue

        char_num = int(char)
        # print(f"Checking if {char_num} is bigger than our current highest: {highest}")
        if char_num > highest:
            # print("it is, setting new highest")
            # set new highest
            highest = char_num
            highest_index = index

    second_highest = 0
    for index, char in enumerate(line):
        if index < highest_index:
            continue
        if index == highest_index:
            continue
        char_num = int(char)
        if char_num > second_highest:
            second_highest = char_num

    answer = f"{highest}{second_highest}"
    return int(answer)


def part1():
    test_lines = [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111",
    ]

    lines = common.get_file_contents(os.path.join(common.DATA_DIR, "day03.txt"))

    answer = 0
    for line in lines:
        result = eval_line(line)
        answer += result
    print(f"Part 1: {answer}")


def eval_line_part2(line: str) -> int:
    # print(f"Checking: {line}")
    highest = 0
    highest_index = None
    line_len = len(line)
    target_len = 12
    first_num_limit = line_len - target_len
    answer = ""

    index = 0
    char = ""
    while True:
        char = line[index]

        # step 1 is we need to find the highest number that still leaves enough room for a 12 digit long number

        # ensure that we haven't gone past our limit of where we still have room
        if index > first_num_limit:
            break

        char_num = int(char)
        # print(f"Checking if {char_num} is bigger than our current highest: {highest}")
        if char_num > highest:
            # print("it is, setting new highest")
            # set new highest
            highest = char_num
            highest_index = index
        index += 1

    answer += line[highest_index]
    # print(f"Answer is now: {answer}")
    highest = 0

    # print("highest_index", highest_index)

    while True:
        chars_remaining = line_len - highest_index
        chars_needed = target_len - len(answer)

        # print(f"Chars Remaining: {chars_remaining}")
        # print(f"Chars Needed: {chars_needed}")

        if chars_needed == 0:
            break

        if chars_remaining < 0:
            break

        # now, we need to build the largest number with the remaining digits
        for i in range(highest_index + 1, line_len):
            char_num = int(line[i])
            # we need to figure out how far we can look for a highest number before we have to leave room

            # print(f"I: {i} - Char: {char_num}")
            potential_end = i + target_len - len(answer)
            # print(f"Potential End: {potential_end} - Line Size: {line_len}")

            if potential_end > line_len:
                # print("We've gone too far into the string, breaking")
                break

            if char_num > highest:
                highest = char_num
                highest_index = i
                # print(f"Found new highest {char_num} at index: {highest_index}")

            if line_len - i >= chars_remaining:
                # print(
                #     "breaking due to index being higher than chars remaining",
                #     i,
                #     chars_remaining,
                # )
                break

        answer += f"{highest}"
        chars_remaining = target_len - len(answer)
        # print(f"Answer is now {answer}")
        highest = 0

    # print(f"Checking: {line} - Answer: {answer}")
    return int(answer)


def part2():
    test_lines = [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111",
    ]
    lines = common.get_file_contents(os.path.join(common.DATA_DIR, "day03.txt"))

    answer = 0
    for line in lines:
        result = eval_line_part2(line)
        answer += result
    print(f"Part 2: {answer}")


if __name__ == "__main__":
    # part1()
    part2()
    # 168804772075812 - Too Low
    # 170887883706617 - Too Low

    # eval_line_part2(
    #     "1112121122222223222222222222112242222232323212322222213112322654342122232"
    #                                                                   654342122232
    # )
