import re

INPUT: list[str] = [line.strip() for line in open("2026/day03.txt")]

# check each tree and treat them like the "top" of a square (which can be rotated)
# find each possible "right" corner of square and calculate the distance from the top
# rotate this distance 90 degrees from each the right and top to find the other two corners these two would shape
# then determine if these locations are in fact trees

# get coordinates of every single tree, line-wise
# storing them as complex numbers because it will make the math much easier
TREES: list[complex] = [[complex(match.start(), i) for match in re.finditer(re.escape('#'), line)] for i, line in enumerate(INPUT)]

def count_squares() -> tuple[int]:
    result1: int = 0
    result2: int = 0

    # for each tree, look at all trees to the right and below
    for line in TREES:
        for top in line:
            # this gets all trees at the same level or below
            for right_lines in TREES[int(top.imag):]:
                for right in right_lines:
                    # make sure that the right is in fact to the right of top
                    if top.real < right.real:
                        # get the difference between bottom right and top
                        # rotate it 90 degrees by multiplying by i
                        diff: complex = (right - top) * 1j
                        # calculate the bottom and left points of the theoretical square
                        bottom = right + diff 
                        left = top + diff
                        # make sure the square would be in bounds
                        if int(bottom.imag) < len(TREES) and int(left.imag) < len(TREES):
                            # make sure the square would be valid
                            if bottom in TREES[int(bottom.imag)] and left in TREES[int(left.imag)]:
                                result2 += 1
                                # if the top and right are horizontal, this is a "perfect" square for part 1
                                if top.imag == right.imag:
                                    result1 += 1

    return (result1, result2)


for result in count_squares():
    print(result)
