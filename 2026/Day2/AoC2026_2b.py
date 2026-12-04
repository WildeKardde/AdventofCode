## Advent of Code, Day 2, Challenge 1
## Rearrange program pattern to enable furthest distance :
## Determine how many total steps each line of orders require
## Assume start on first 'r', count steps to next letter (r->o is one step, r -> g is three steps)
## Repeat through complete order list
## Practice 1 results in 33 steps.  Practice 2 results in 55 steps.  Practice 3 results in 103 steps.

## Variables
patternlist = ["r", "o", "y", "g", "b", "v"]
distancepatternlist = ["r", "v", "b", "g", "y", "o"]
listofwaypoints = []
newlistofwaypoints = []
totalsteps = 0
waypointindex = 0
origin = 0

## Get input
#with open("practice_2a.dat") as file:
#with open("practice_2b.dat") as file:
#with open("practice_2c.dat") as file:
with open("live.dat") as file:
    for line in file:
        listofwaypoints.append(line.strip())

listofwaypoints = list(listofwaypoints[0])
maxwaypoint = len(listofwaypoints)

print (distancepatternlist)
print (listofwaypoints)

## Rearrange listofwaypoints
for colour in distancepatternlist:
    for step in listofwaypoints:
        if step == colour:
            newlistofwaypoints.append(step)

print (newlistofwaypoints)

for step in newlistofwaypoints:
    print (step)
    goal = patternlist.index(step)

    if origin == goal:
        stepcount = 6
    elif origin < goal:
        stepcount = goal - origin
    elif origin > goal:
        stepcount = (goal - origin) + 6
    totalsteps += stepcount
    origin = goal

print(totalsteps)

