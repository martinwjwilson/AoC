def part_one(input_data):
    first_number = max(set(input_data), key=input_data.count)
    input_data = [i for i in input_data if i != first_number]
    second_number = max(set(input_data), key=input_data.count)
    input_data = [i for i in input_data if i != second_number]
    third_number = max(set(input_data), key=input_data.count)
    print(int(first_number) * int(second_number) * int(third_number))

def part_two(input_data):
    first_number = min(set(input_data), key=input_data.count)
    input_data = [i for i in input_data if i != first_number]
    second_number = min(set(input_data), key=input_data.count)
    input_data = [i for i in input_data if i != second_number]
    third_number = min(set(input_data), key=input_data.count)
    print(int(first_number) * int(second_number) * int(third_number))

def get_input() -> list[str]:
    f = open('input.txt', 'r')
    content = f.read()
    return content.split("\n")

def process_input(_instructions):
    processed_instructions = []
    return processed_instructions
    # for instruction in _instructions:
    #     direction = instruction[0]
    #     distance = int(instruction[1:])
    #     processed_instructions.append(Instruction(direction, distance))
    # return processed_instructions

if __name__ == '__main__':
    raw_input = get_input()
    part_one(raw_input)
    part_two(raw_input)
