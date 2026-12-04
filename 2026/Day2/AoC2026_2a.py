## Advent of Code, Day 2, Challenge 1
## Using a repeating pattern of roygbvroygbv :
## Determine how many total steps each line of orders require
## Assume start on first 'r', count steps to next letter (r->o is one step, r -> g is three steps)
## Repeat through complete order list
## Practice 1 results in 11 steps.  Practice 2 results in 30 steps.  Practice 3 results in 35 steps.

## Variables
patternlist = ["r", "o", "y", "g", "b", "v", "r", "o", "y", "g", "b", "v"]
listofwaypoints = []
totalsteps = 0
waypointindex = 0
origin = 0

## Get input
#with open("practice.dat") as file:
#with open("practice2.dat") as file:
#with open("practice3.dat") as file:
with open("live.dat") as file:
    for line in file:
        listofwaypoints.append(line.strip())

listofwaypoints = list(listofwaypoints[0])
maxwaypoint = len(listofwaypoints)

print (patternlist)
print (listofwaypoints)

for step in listofwaypoints:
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

