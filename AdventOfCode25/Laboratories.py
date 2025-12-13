"""solution for day 7 of AoC25 https://adventofcode.com/2025/day/7"""

def read_file(fname):
    with open(fname, "r", encoding='utf-8') as f:
        memory = []
        for line in f:
            memory.append(list(line.strip()))
        return memory
    
def part_1(rows):
    for row in rows:
        if rows.index(row) == 0:
            for char in row:
                if char == "S":
                    positions = {row.index(char)}
                    break
        else:
            for position in positions:
                if row[position] == "^":
                    positions.add(position - 1)
                    positions.add(position + 1)
                    positions.remove(position)
    return len(positions)



# def part_2(items):



def main():
    testfile = read_file('test.txt')
    puzzle_input = read_file('input.txt')
    print(f'First Part Test: {part_1(testfile)}')
    print(f'First Part Answer: {part_1(puzzle_input)}')
    # print(f'Second Part Test: {part_2(testfile)}')
    # print(f'Second Part Answer: {part_2(puzzle_input)}')

if __name__ == '__main__':
    main()
