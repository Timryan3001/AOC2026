from pathlib import Path
from collections import Counter
import math

INPUT = Path(__file__).parent.parent / "inputs" / "day01.txt"

with open(INPUT) as f:
    data = f.read().splitlines()

# print(data)

parsed = Counter(data)

top_3 = parsed.most_common(3)

actual_numbers = [x[0] for x in top_3]

nums = list(map(int,actual_numbers))

pt1 = math.prod(nums)

#part 2 is asking us to find the least common, so we just need to read from the other end of whatever the most_common thing gives us

bottom_3 = parsed.most_common()[:-4:-1]

print(bottom_3)

pt_2_actual_numbers = [x[0] for x in bottom_3]

pt_2_nums = list(map(int,pt_2_actual_numbers))

pt2 = math.prod(pt_2_nums)

print(pt2)