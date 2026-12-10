from functools import partial
from itertools import product
from collections import deque


INPUT: str = [line.strip() for line in open("2026/day05.txt")][0]
buttons: list[partial] = []

for button in INPUT.split(' '):
    if '/' in button:
        val = int(button[-2])
        def divide(x: str, y: int):
            return str(int(x) // y)
        buttons.append(partial(divide, y=val))
    elif '*' in button:
        val = int(button[-2])
        def multiply(x: str, y: int):
            return str(int(x) * y)
        buttons.append(partial(multiply, y=val))
    elif '->' in button:
        val1 = button[1]
        val2 = button[-2]
        def replace(x: str, target: str, replacer: str):
            return x.replace(target, replacer)
        buttons.append(partial(replace, target=val1, replacer=val2))
    elif 'bksp' in button:
        def backspace(x: str):
            return x[:-1] if len(x) > 1 else '0'
        buttons.append(partial(backspace))
    elif 'oct' in button:
        def octal(x: str):
            return str(oct(int(x)))[2:]
        buttons.append(partial(octal))
    else:
        val = button[1]
        def normal_button(x: str, digit: str):
            if x == '0':
                return digit
            return x + digit
        buttons.append(partial(normal_button, digit=val))


def part1(buttons):
    display_results: set = set()

    for i in range(3):
        for prod in product(buttons, repeat=i+1):
            microwave_display = '0'
            for button in prod:
                microwave_display = button(microwave_display)

            display_results.add(int(microwave_display))

    return sum(display_results)


def part2(buttons):
    displays = set([0])
    queue = deque(displays)

    while queue:
        display = str(queue.pop())
        # print(f'BEFORE:)
        # print(f'QUEUE: {queue}')
        # print(f'DISPLAYS: {displays}')
        # print(f'DISPLAY: {display}')

        for button in buttons:
            new_display = button(display)
            # print(f'NEW DISPLAY: {new_display}')
            if int(new_display) not in displays and len(new_display) <= 4:
                queue.append(new_display)
                displays.add(int(new_display))

        # print(f'AFTER:)
        # print(f'QUEUE: {queue}')
        # print(f'DISPLAYS: {displays}')

    return sum(displays)



print(part1(buttons))
print(part2(buttons))
