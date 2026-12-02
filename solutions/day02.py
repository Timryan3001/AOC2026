from pathlib import Path
from collections import Counter
import itertools

INPUT = Path(__file__).parent.parent / "inputs" / "day02.txt"

with open(INPUT) as f:
    program = "r" + f.read()

# print(program)

waypoints = "roygbv"

distances = {}

for a in waypoints:
    for b in waypoints:
        if a == b :
            distances[(a,b)] = 6
        else :
            distances[(a,b)] = (waypoints.index(b) - waypoints.index(a)) % 6

# print(distances)

program_tuples = list(itertools.pairwise(program))

# print(program_tuples)

steps = 0

for t in program_tuples:
    steps += distances[t] 

# print(steps)

# so part 2 is asking us to build out the longest possible, if I have all of the letters in my input I think this will be fairly trivial to just rearrange them in a not particularly smart way? Longest distance is always going to be 6. We don't have a Y so just walking through this it's always going to start at r, be all the r's, then it's all the v's, then it's all the b's then it's all the g's and finally all the o's

s = set(list(program))

# print(s)

occurances = Counter(program)

# print(occurances)

new_program = "r"*occurances["r"]+"v"*occurances["v"]+"b"*occurances["b"]+"g"*occurances["g"]+"o"*occurances["o"]

# print(new_program)

new_program_tuples = list(itertools.pairwise(new_program))

pt_2_steps = 0

for t in new_program_tuples:
    pt_2_steps += distances[t]

print(pt_2_steps)
