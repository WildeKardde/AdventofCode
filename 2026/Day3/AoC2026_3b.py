## Advent of Code 2026, Day 3, 2nd Challenge
## Given input maps of . = ground and # = tree
## Count the number of squares AND rotated squares formed by trees throughout the map
## Practice maps 2a, 2b, 2c, 2d all have 1 square.
## Practice maps 2e, 2f both have 6 squares.
## Practice map 2g has 5 squares; practice map 2h has 196 squares.

## Locate X and Y difference between two grid points in lists
def determinedistance(pointone, pointtwo):
    if pointone[1] <= pointtwo[1]:
        xdist = pointtwo[1] - pointone[1]
    else:
        xdist = pointone[1] - pointtwo[1]
    ydist = pointtwo[0] - pointone[0]
#    return xdist + ydist
    return xdist, ydist

## Initialize Variables
treemap = []
treelocations = []
currenttree = []
tmi = 0
currentvertical = 0
currenthorizontal = 0
treecount = 0
firsttree = []
secondtree = []
thirdtree = []
fourthtree = []
squarecount = 0
winning = 0

## Get input and convert to array
#with open("practice_2a.dat") as file:
#with open("practice_2b.dat") as file:
#with open("practice_2c.dat") as file:
#with open("practice_2d.dat") as file:
#ith open("practice_2e.dat") as file:
#with open("practice_2f.dat") as file:
#with open("practice_2g.dat") as file:
#with open("practice_2h.dat") as file:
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

## Compare tree locations for squares
## How to determine, mathematically, rotated squares?
## Find 3 additional trees with same X-diff + Y diff from original tree
## In-program function to determine X-diff and Y-diff?

## d12x = d34x = d13y = d24y; d12y = d34y = d13x = d24x

while treecount < len(treelocations):
    print (" ")
    winning = 0
    countthree = 0
    secondtreestep = 1
    firsttree = treelocations[treecount]
    dist12x = 0
    dist12y = 0
    print ("Location of first tree: ", firsttree, "Position in list: ", treecount)
    while treecount + secondtreestep < len(treelocations):
        thirdtreestep = 1
        winning = 0
        secondtree = treelocations[treecount + secondtreestep]
        distbottom = 0
        dist12x, dist12y = determinedistance(firsttree, secondtree)
        print ("Location of second tree: ", secondtree, "Position in list: ", treecount + secondtreestep)
        print ("X Distance between first and second tree:", dist12x)
        print ("Y Distance between first and second tree: ", dist12y)
        while treecount + secondtreestep + thirdtreestep < len(treelocations):
            winning = 0
            if winning == 1:
                print ("Breaking the third loop due to winning.")
                break
            winning = 0
            fourthtreestep = 1
            thirdtree = treelocations[treecount + secondtreestep + thirdtreestep]
            dist13x, dist13y = determinedistance(firsttree, thirdtree)
            print ("Location of third tree: ", thirdtree, "Position in list: ", treecount + secondtreestep + thirdtreestep)
            print ("X Distance between first and third tree: ", dist13x)
            print ("Y Distance between first and third tree: ", dist13y)
            if dist13x == dist12y and dist13y == dist12x:
                while treecount + secondtreestep + thirdtreestep + fourthtreestep < len(treelocations):
                    fourthtree = treelocations[treecount + secondtreestep + thirdtreestep + fourthtreestep]
                    print ("Tree positions in list: ", treecount, treecount + secondtreestep, treecount + secondtreestep + thirdtreestep, treecount + secondtreestep + thirdtreestep + fourthtreestep)
                    print ("Location of fourth tree: ", fourthtree)
                    dist24x, dist24y = determinedistance(secondtree, fourthtree)
                    dist34x, dist34y = determinedistance(thirdtree, fourthtree)
                    dist14x, dist14y = determinedistance(firsttree, fourthtree)
                    dist23x, dist23y = determinedistance(secondtree, thirdtree)
                    print ("X Distance between second and fourth tree: ", dist24x)
                    print ("Y Distance between second and fourth tree: ", dist24y)
                    if dist13x == dist24x and dist13y == dist24y and dist12x == dist34x and dist12y == dist34y and dist14x == dist23y and dist14y == dist23x:
                        winning = 1
                        squarecount += 1
                        print ("Found one!  Breaking the loop.\n")
                        break
                    fourthtreestep += 1
            thirdtreestep += 1
        secondtreestep += 1
    treecount += 1

print ("\nTotal number of squares: ", squarecount)

