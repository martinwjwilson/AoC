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

def part_two(program_instructions):
    total_duplicates = calculate_number_of_duplicates(program_instructions)
    print(total_duplicates * 6)

def calculate_number_of_duplicates(program_instructions):
    total_duplicates = 0
    for key in COLOUR_PATTERN:
        number_of_occurrences = program_instructions.count(key)
        if number_of_occurrences > 0:
            number_of_occurrences -= 1
        print(f"There are {number_of_occurrences} duplicate occurrences of {key}")
        total_duplicates += number_of_occurrences
    return total_duplicates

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
    test_input = "rrbbyy"
    part_two(test_input)

# 5953