from collections import deque, Counter

INPUT: str = [line for line in open("2026/day02.txt")][0].strip()
LINE_ORDER: list[str] = ['r', 'o', 'y', 'g', 'b', 'v']


def modify_instructions(instructions: str):
    new_instructions: str = []
    count_each_instruction = Counter(instructions)
    distance_order: deque[str] = deque([i for i in reversed(LINE_ORDER)], maxlen=6)
    distance_order.appendleft(distance_order[-1])

    new_instructions = ''.join([item * count_each_instruction[item] for item in distance_order])
    return new_instructions


def traverse(instructions: str) -> int:
    queue: deque[str] = deque(LINE_ORDER, maxlen=6)
    result: int = 0
    for instruction in instructions:
        track = result
        while queue[0] != instruction or track == result:
            queue.append(queue[0])
            result += 1

    return result


print(traverse(INPUT))
print(traverse(modify_instructions(INPUT)))
