
# some things we know to be true:
# 1. if there are only blanks or one actual colour and all blanks, the length is 1
# 2. the minimum length of an instruction is the number of non-blanks in the actual code
# THEREFORE the minimum length of an instruction is the number of unique colours not including blanks
# 3. if a letter exists within the minimum instruction length on the code, it must be in that position in the instruction

# if you split the code into chunks of size N, where N is the instruction length,
# by overlapping all the chunks and overriding any blank with the letter of the next chunk
# you can effectively find any constradictions and then increase the chunk size by 1 if there are
# if at the end of the overlap/collapse you have blanks, those are valid as they could be anything

# so what we want is to start with the minimum size of the instruction N, split the code into chunks of length N 
# then collapse each chunk into the next and increase the chunk size by one if there are any contradictions
# we would have to artificially increase the size of last chunk to make sure it fits the right size 
# we can do this by appending '?'

from enum import Enum
from itertools import zip_longest, chain
from functools import reduce

class Colour(Enum):
    RED = 'r'
    ORANGE = 'o'
    YELLOW = 'y'
    GREEN = 'g'
    BLUE = 'b'
    VIOLET = 'v'
    BLANK = '?'
    ERROR = '-'

CODES: list[list[Colour]] = [[Colour(c) for c in line.strip()] for line in open("2026/day04.txt")]

def collapse_chunks(lchunk: list[Colour], rchunk: list[Colour]) -> list[Colour]:
    if lchunk == [Colour.ERROR] or rchunk == [Colour.ERROR]:
        return [Colour.ERROR]

    collapsed_chunk: list[Colour] = []
    for l, r in zip_longest(lchunk, rchunk, fillvalue=Colour.BLANK):
        # if l is blank, append r
        # if r is blank, append l 
        # otherwise compare and append
        if l == Colour.BLANK:
            collapsed_chunk.append(r)
        elif r == Colour.BLANK:
            collapsed_chunk.append(l)
        elif l == r:
            collapsed_chunk.append(l)
        # if none of these are true, l != r and therefore there's an instruction contradiction
        else:
            return [Colour.ERROR]

    return collapsed_chunk

def define_instruction_length(code: list[Colour]):
    # minimum length of the code is the number of unique elements, excluding blanks
    distinct_colours: set = set(code)
    if Colour.BLANK in distinct_colours:
        distinct_colours.remove(Colour.BLANK)
    # if the length is 0, it's all ?. If it's 1, then it's all ? and one other letter which is the same result 
    if len(distinct_colours) == 0 or len(distinct_colours) == 1:
        return 1
    # from minimum length N until the length of the code:
    for n in range(len(distinct_colours), len(code)):
        # split the code into chunks of size N 
        chunks: list[list[Colour]] = [code[i:i + n] for i in range(0, len(code), n)]
        # collapse the chunks
        final_chunk: list[Colour] = reduce(collapse_chunks, chunks)
        # do this until getting a non-error instruction
        if final_chunk != [Colour.ERROR]:
            return len(final_chunk)

    return len(code)


# part 1
instruction_lengths: list[int] = [define_instruction_length(code) for code in CODES]
print(sum(instruction_lengths))

# part 2
mega_instruction: list[Colour] = list(chain.from_iterable(CODES))
print(define_instruction_length(mega_instruction))
