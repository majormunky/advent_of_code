import common
import os
import collections

def part01():
    filepath = os.path.join(common.DATA_DIR, "day01_input.txt")
    lines = common.get_file_contents(filepath)

    counter = collections.Counter()

    for line in lines:
        counter[line] += 1

    most_common = counter.most_common(3)

    result: int = int(most_common[0][0]) * int(most_common[1][0]) * int(most_common[2][0])

    print(result)


def part02():
    filepath = os.path.join(common.DATA_DIR, "day01_input.txt")
    lines = common.get_file_contents(filepath)

    counter = collections.Counter()

    for line in lines:
        if line == "":
            continue
        counter[line] += 1

    least = counter.most_common()

    result = int(least[-1][0]) * int(least[-2][0]) * int(least[-3][0])

    print(result)


def main():
    part01()
    part02()


if __name__ == "__main__":
    main()
