"""solution for day 5 of AoC25 https://adventofcode.com/2025/day/5"""

def read_file(fname):
    """reads file and saves content in list, deviding by comma 

    Args:
        fname (_type_): File Name

    Returns:
       list: list of inputs from file
    """
    ranges, ingredients, emptyline_check = [], [], False

    with open(fname, "r", encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line == '':
                emptyline_check = True
                continue
            if emptyline_check:
                ingredients.append(line)
            else:
                ranges.append(line)
        return ranges, ingredients


def part_1(ranges, ingredients):
    fresh = 0
    for spoil_range in ranges:
        spoil_range = spoil_range.split('-')
        start_range, end_range = spoil_range[0], spoil_range[1]
        for ingredient in ingredients:
            if int(start_range) <= int(ingredient) <= int(end_range):
                fresh += 1
                ingredients.remove(ingredient)
    return fresh





def part_2(ranges, ingredients):
    
    result = []
    right = sorted(ranges)
    for spoil_range in right:
        spoil_range = spoil_range.split('-')
        start, end = int(spoil_range[0]), int(spoil_range[1])
        if not result:
            result.append((start, end))
            continue
        last_start, last_end = result[-1]
        if start <= last_end:
            result[-1] = (min(last_start, start), max(last_end, end))
        else:
            result.append((start, end))
    return result

        





def main():
    """calls function that reads file and prints count from function that finds

    """
    puzzle_input1, puzzle_input2 = read_file('input.txt')
    testfile1, testfile2 = read_file('test.txt')
    print(f'First Part Test: {part_1(testfile1, testfile2)}')
    print(f'First Part Answer: {part_1(puzzle_input1, puzzle_input2)}')
    print(f'Second Part Test: {part_2(testfile1, testfile2)}')
    print(f'Second Part Answer: {part_2(puzzle_input1, puzzle_input2)}')

if __name__ == '__main__':
    main()
