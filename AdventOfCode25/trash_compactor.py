"""solution for day _ of AoC25 https://adventofcode.com/2025/day/_"""
from math import prod

def read_file(fname):
    """reads file with given file name, create matrix, rotates matrix, 
    converting it into list of dicts with numbers and sign keys, converting all
    string nums in ints

    Args:
        fname (string): file name

    Returns:
        _type_: list of dicts composed from columns from input
    """    
    with open(fname, "r", encoding='utf-8') as f:
        memory = []
        lines = []
        for line in f:
            lines.append(line.strip().split())
        # rotate matrix
        lines = list((zip(*lines)))
        # convert matrix into list of dicts
        for line in lines:
            line = list(line)
            memory.append(
                {'nums': list(map(int, line[:-1])), 'sign': line[-1]})
    return memory
    


    
def part_1(columns):
    """takes dicts, sum or multiply all nums, sums all answers

    Args:
        columns (list): list of dicts with numbers and sings from input

    Returns:
        int: answer
    """    
    answer = 0
    for column in columns:
        if column['sign'] == '+':
            answer += sum(column['nums'])
        else:
            answer += prod(column['nums'])
    return answer


def part_2(columns):
    answer = 0
    list_nums = []
    for column in columns:
        # present to you: abomination
        abomination = list(reversed(list(map(list, list(map(str, sorted(column['nums'])))))))
        for i in range(1 ,len(abomination[0]) + 1):
            nums = []
            for num in abomination:
                if len(num) >= i:
                    nums.append(num[-i])
            nums = ''.join(nums)
            list_nums.append(nums)
        if column['sign'] == '+':
            answer += sum(column['nums'])
        else:
            answer += prod(column['nums'])
    return answer



def main():
    """calls function that reads file and prints count from function that finds

    """
    testfile = read_file('test.txt')
    puzzle_input = read_file('input.txt')
    print(f'First Part Test: {part_1(testfile)}')
    print(f'First Part Answer: {part_1(puzzle_input)}')
    print(f'Second Part Test: {part_2(testfile)}')
    print(f'Second Part Answer: {part_2(puzzle_input)}')

if __name__ == '__main__':
    main()
