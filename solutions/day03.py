from pathlib import Path
INPUT = Path(__file__).parent.parent / "inputs" / "day03.txt"

with open(INPUT) as f:
    matrix = f.read().splitlines()

print(matrix)

# first step is to find all the trees and whack them in a set

def find_all_trees(matrix):
    trees = set()
    rows, cols = len(matrix) , len(matrix[0])
    for y in range(rows):
        for x in range(cols):
            if matrix[y][x] == "#":
                trees.add((y,x))
    return(trees)

# print(find_all_trees(matrix))

# we can now look at all the trees in the set, find if there
# is a tree on the diag, then we can just check the corners
# that line would make if there was a square around it

def find_all_squares(trees):
    squares = 0 
    for (y1,x1) in trees:
        for (y2,x2) in trees:
            # stop each cell from finding itself
            if (y1,x1) != (y2,x2):
                dy = y2-y1
                dx = x2-x1
                # stop the double counting
                if dx > 0:
                    if dy == dx and (y1,x2) in trees and (y2,x1) in trees :
                        squares += 1
    return(squares)

# so for part 2 we also have to consider that the squares in
# the grid may be rotated. nice example below

#    .A...
#    ....B
#    .....
#    D....
#    ...C.

# so if we go clockwise from the top we have 
# dy=1, dx =3, 
# then dy=3, dx=-1, 
# then dy=-1, dx=-3, 
# then dy=-3, dx=1

# so the relationship here can be simplified. we can get from a - b
# this means going 3 down and 1 left then to get from a to d and 
# b to c we can do a similar move, 3 down and 1 left

# in another example 

#    ..A..
#    .....
#    D...B
#    .....
#    ..C..

# same thing works, across 2, down 2 is what we need to do for a - b 
# then we can go 2 down and 2 left to get a - d, and 2 down and 
# 2 left to get from b - c 

# this does also work for regular squares too

def find_rotated_squares(trees):
    squares = 0
    for (y1, x1) in trees:
        for (y2, x2) in trees:
            if (y1,x1) != (y2,x2):
                dy = y2-y1
                dx = x2-x1
                rdy = dx
                rdx = -dy
                C = (y2 + rdy, x2 + rdx)
                D = (y1 + rdy, x1 + rdx)
                if C in trees and D in trees:
                    squares += 1
    # im counting each sqwuare 4 times I think, no idea how to stop it
    # hopefully theres no edge case which breasks dividing by 4
    return(squares/4)

print(find_all_squares(find_all_trees(matrix))) #pt1

print(find_rotated_squares(find_all_trees(matrix))) #pt2


