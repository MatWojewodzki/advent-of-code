from itertools import product
from queue import Queue

def modify_display(display: int, button: str, display_max_len: int | None = None) -> tuple[int, bool]:
    if button[0] == '*':
        display *= int(button[1:])
    elif button[0] == '/':
        display //= int(button[1:])
    elif button.find("->") != -1:
        display = int(str(display).replace(*button.split("->")))
    elif button == 'oct':
        display = int(oct(display)[2:])
    elif button == 'bksp':
        display = 0 if display < 10 else int(str(display)[:-1])
    else:  # [A]
        display = int(button) if display == 0 else int(str(display) + button)

    return display, display_max_len is None or len(str(display)) <= display_max_len


def number_sum(numbers: set[int]) -> int:
    result = 0
    for number in numbers:
        result += number
    return result


def main():
    buttons: list[str] = []
    with open("input") as f:
        for button in f.read().strip().split(" "):
            buttons.append(button[1:-1])

    numbers_reached = { 0 }
    for button_set in product(buttons, repeat=3):
        display = 0
        for button in button_set:
            display = modify_display(display, button)[0]
            numbers_reached.add(display)

    print(number_sum(numbers_reached))

    numbers_reached: set[int] = set()
    numbers_to_process: Queue[int] = Queue()
    numbers_to_process.put(0)
    while not numbers_to_process.empty():
        display = numbers_to_process.get()
        for button in buttons:
            display_result = modify_display(display, button, 4)
            if display_result[1] and display_result[0] not in numbers_reached:
                numbers_to_process.put(display_result[0])
                numbers_reached.add(display_result[0])

    print(number_sum(numbers_reached))

if __name__ == "__main__":
    main()