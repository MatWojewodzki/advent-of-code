def check_instructions(barcode: str, instructions: list[str]) -> bool:
    instruction_count = len(instructions)
    for idx, color in enumerate(barcode):
        if color == '?' or color == instructions[idx % instruction_count]:
            continue
        if instructions[idx % instruction_count] == '?':
            instructions[idx % instruction_count] = color
            continue
        return False
    return True


def find_instruction_count(barcode: str) -> int:
    instructions_found = False
    instruction_count = 1
    while not instructions_found:
        instructions = list(barcode[:instruction_count])
        instructions_found = check_instructions(barcode, instructions)
        instruction_count += 1
    return instruction_count - 1

def main():
    giant_barcode = ""
    total_instructions = 0
    with open("input") as f:
        for line in f.readlines():
            line = line.strip()
            total_instructions += find_instruction_count(line)
            giant_barcode += line

    print(total_instructions)
    print(find_instruction_count(giant_barcode))

if __name__ == "__main__":
    main()