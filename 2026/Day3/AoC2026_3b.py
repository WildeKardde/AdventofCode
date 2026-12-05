## Advent of Code 2026, Day 3, 2nd Challenge
## Given input maps of . = ground and # = tree
## Count the number of squares AND rotated squares formed by trees throughout the map
## Practice maps 2a, 2b, 2c, 2d all have 1 square.
## Practice maps 2e, 2f both have 6 squares.
## Practice map 2g has 5 squares; practice map 2h has 196 squares.

## Initialize Variables
treemap = []
treelocations = []
currenttree = []
tmi = 0
currentvertical = 0
currenthorizontal = 0
treecount = 0
topleft = []
topright = []
bottomleft = []
bottomright = []
squarecount = 0

## Get input and convert to array
with open("practice_2a.dat") as file:
#with open("practice_2b.dat") as file:
#with open("practice_2c.dat") as file:
#with open("practice_2d.dat") as file:
#with open("practice_2e.dat") as file:
#with open("practice_2f.dat") as file:
#with open("practice_2g.dat") as file:
#with open("practice_2h.dat") as file:
#with open("live.dat") as file:
    for line in file:
        treemap.append(line.strip())
while tmi < len(treemap):
    treemap[tmi] = list(treemap[tmi])
    tmi += 1

# Verify input conversion
print (treemap)

# Generate list of only tree locations
farright = len(treemap[0])
farbottom = len(treemap)

print ("Size of map: ",farright, "x", farbottom)

while currentvertical < farbottom:
    currenthorizontal = 0
    while currenthorizontal < farright:
#        print (currentvertical, currenthorizontal)
        if treemap[currentvertical][currenthorizontal] == '#':
            currenttree.append(currentvertical)
            currenttree.append(currenthorizontal)
            treelocations.append(currenttree)
            currenttree = []
        currenthorizontal += 1
    currentvertical += 1

print ("Tree grid points: ", treelocations)

## Compare tree locations for squares
## How to determine, mathematically, rotated squares?