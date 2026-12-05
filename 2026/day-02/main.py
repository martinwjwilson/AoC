COLOUR_PATTERN = {"r": 1,
                  "o": 2,
                  "y": 3,
                  "g": 4,
                  "b": 5,
                  "v": 6}

def part_one(program_instructions):
    current_letter = "r"
    total_distance = 0

    for instruction in program_instructions:
        distance = calculate_distance(current_letter, instruction)
        total_distance += distance
        current_letter = instruction

    print(total_distance)

def calculate_distance(current_letter, next_letter):
    distance = COLOUR_PATTERN[next_letter] - COLOUR_PATTERN[current_letter]
    if distance <= 0:
        distance += 6
    return distance

def get_input() -> str:
    f = open('input.txt', 'r')
    content = f.read()
    return content

if __name__ == '__main__':
    main_input = get_input()
    part_one(main_input)
