## Advent of Code, 2026, Day 3, 1st Challenge
## Given input maps of . = ground and # = tree
## Count the number of squares formed by trees throughout the map
## Practice maps a, b, c, d all have 1 square.
## Practice maps e, f, g, h all have 2 squares.
## Practice map i has 5 squares; practice map j has 30 squares.

## Currently failing testcase D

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
#with open("practice_1a.dat") as file:
#with open("practice_1b.dat") as file:
#with open("practice_1c.dat") as file:
#with open("practice_1d.dat") as file:
#with open("practice_1e.dat") as file:
#with open("practice_1f.dat") as file:
#with open("practice_1g.dat") as file:
#with open("practice_1h.dat") as file:
#with open("practice_1i.dat") as file:
#with open("practice_1j.dat") as file:
with open("live.dat") as file:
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

# Compare tree locations for rectangles

## NEED TO DO
## Loop 1 - Step through treelocations
## Loop 2 - For current treelocation, loop through for all other treelocations on same treelocation[y]
## Code for generating and checking for squares based on distance between topleft and topright seems usable

#while treecount < len(treelocations):
#    bottomleft = []
#    bottomright = []
#    toopright = []
#    xdist = 0
#    goaly = 0
#    topleft = treelocations[treecount]
#    if treecount + 1 < len(treelocations) and topleft[0] == treelocations[treecount+1][0]:
#        topright = treelocations[treecount+1]
##    if topleft[0] == nexttree[0]:
#        xdist = topright[1] - topleft[1]
#        if topleft[0] + xdist < farbottom:
#            goaly = topleft[0] + xdist
#            bottomleft.append(goaly)
#            bottomleft.append(topleft[1])
#            bottomright.append(goaly)
#            bottomright.append(topright[1])
#            print ("Treecount: ", treecount, "First: ", topleft, "Second: ", topright, "Third: ", bottomleft, "Fourth: ", bottomright, "XDist: ", xdist)
#            if bottomleft in treelocations and bottomright in treelocations:
#                if topleft[0] < bottomleft[0] and topright[0] < bottomright[0]:
#                    squarecount += 1
#    treecount += 1

while treecount < len(treelocations):
    linestep = 1
    xdist = 0
    goaly = 0
    topleft = treelocations[treecount]
    while treecount + linestep < len(treelocations) and topleft[0] == treelocations[treecount + linestep][0]:
        bottomleft = []
        bottomright = []
        topright = treelocations[treecount + linestep]
        xdist = topright[1] - topleft[1]
        if topleft[0] + xdist < farbottom:
            goaly = topleft[0] + xdist
            bottomleft.append(goaly)
            bottomleft.append(topleft[1])
            bottomright.append(goaly)
            bottomright.append(topright[1])
            print ("Treecount: ", treecount, "Linestep: ", linestep, "XDist: ", xdist)
            print ("First: ", topleft, "Second: ", topright, "Third: ", bottomleft, "Fourth: ", bottomright)
            if bottomleft in treelocations and bottomright in treelocations:
                print ("We have a square.")
                squarecount += 1
        linestep += 1
    treecount += 1


# print ("First tree: ", topleft, "Next tree: ", nexttree, "XDist between trees: ", xdist)

print (squarecount)


# while topleft[1] < farright and topleft[0] < farbottom:
