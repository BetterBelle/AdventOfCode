from __future__ import annotations
from enum import Enum
from functools import reduce

inputFile = open('2015/day06.txt')
# set of instructions
class InstructionSet(Enum):
    TOGGLE : int = 0
    TURN_OFF : int = 1
    TURN_ON : int = 2

# instruction data
class Instruction():
    instruction : InstructionSet = InstructionSet.TOGGLE
    x_start : int = 0
    x_end : int = 0
    y_start : int = 0
    y_end : int = 0

# build instructions
instruction_list : list[Instruction] = []
for line in inputFile.readlines():
    next_instruction = Instruction()
    line = line.strip().split(' ')

    if line[1] == 'on':
        next_instruction.instruction = InstructionSet.TURN_ON
    elif line[1] == 'off':
        next_instruction.instruction = InstructionSet.TURN_OFF

    next_instruction.y_start, next_instruction.x_start = [int(x) for x in line[1 + min(1, next_instruction.instruction.value)].split(',')]
    next_instruction.y_end, next_instruction.x_end = [int(x) for x in line[3 + min(1, next_instruction.instruction.value)].split(',')]
    instruction_list.append(next_instruction)

# lights, 1000 by 1000
# tuple for part1 and part2 at index 0 and 1 respectively
lights = [[(False,0) for _ in range(1000)] for _ in range(1000)]

for instruction in instruction_list:
    for i in range(instruction.y_start, instruction.y_end + 1):
        for j in range(instruction.x_start, instruction.x_end + 1):
            if instruction.instruction == InstructionSet.TOGGLE:
                lights[i][j] = (not lights[i][j][0], lights[i][j][1] + 2) 
            if instruction.instruction == InstructionSet.TURN_ON:
                lights[i][j] = (True, lights[i][j][1] + 1)
            if instruction.instruction == InstructionSet.TURN_OFF:
                lights[i][j] = (False, max(lights[i][j][1] - 1, 0))

# double reduction, once on each row then on each result from the rows
results = reduce(lambda x, y: (x[0] + y[0], x[1] + y[1]), [reduce(lambda x, y: (x[0] + y[0], x[1] + y[1]), row) for row in lights])
print(results) # format: (part1result, part2result)
