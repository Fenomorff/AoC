"""solution for day 1 of AoC25 https://adventofcode.com/2025/day/2"""

def read_file(fname):
    """Reading file, returning list of rotations

    Args:
        fname (str): file name

    Returns:
        list: list of rotations
    """
    with open(fname, "r", encoding="utf-8") as f:
        memory = []
        for line in f:
            memory.append(line.strip())
        return memory


def part_1(rotations):
    """create counter and position (50). takes rotation,
      separates directions and distance, adds/substracts distance
      from position %100. Counter += 1 if position = 0. Return couner


    Args:
        rotations (list): list of rotations

    Returns:
        int: answer for part 1
    """
    position = 50
    count = 0
    for rotation in rotations:
        direction = rotation[0]
        distance = int(rotation[1:])
        if direction == "L":
            position -= distance
        elif direction == "R":
            position += distance
        if position % 100 == 0 or position == 0:
            count += 1
    return count


def part_2(rotations):
    """create counter and position (50) vars. takes rotation, separates
      directions and distance, looping rotation +/- 1 with check if its zero. 

    Args:
        rotations (list): list of rotations

    Returns:
        int: answer 
    """
    position = 50
    count = 0
    for rotation in rotations:
        distance = int(rotation[1:])
        if rotation[0] == "L":
            for _ in range(distance):
                position = (position % 100) - 1
                if position == 0:
                    count += 1
        else:
            for _ in range(distance):
                position = position % 100 + 1
                if position == 100:
                    count += 1
    return count


def main():
    """Stores value from two files(puzzle and test), than calls functions for
      part 1 & 2 for each value
    """
    testfile = read_file('test.txt')
    puzzle_input = read_file('input.txt')
    print(f'Part 1 Test Answer: {part_1(testfile)}')
    print(f'Part 1 Answer: {part_1(puzzle_input)}')
    print(f'Part 2 Test Answer: {part_2(testfile)}')
    print(f'Part 2 Answer: {part_2(puzzle_input)}')


if __name__ == '__main__':
    main()
