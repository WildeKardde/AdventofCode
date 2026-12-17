## Advent of Code, 2025, Day 1, Challenge 2
##
## Safe has a dial with numbers 0 - 99 in order
## Input gives a sequence of rotations, showing direction and distance
## Dial starts at 50
## Result is number of times dial is left at or passes through 0 during a rotation
## Practice answer is 6
## Live answer is 6228

## Setup Variables
inputlist = []
dialposition = int(50)
listposition = 0
distitem = 0
onzero = 0

## Pull input
#for line in open("practice_1.dat"):
for line in open("live.dat"):
    inputlist.append(line.strip())

print (inputlist)

while listposition < len(inputlist):
    listitem = inputlist[listposition]
    listitem = list(listitem)
    print (listitem)

    # Determine spin distance

    if len(listitem) == 2:
        distitem = int(listitem[1])
    elif len(listitem) == 3:
        distitem = int(listitem[1]) * 10 + int(listitem[2])
    elif len(listitem) == 4:
        distitem = int(listitem[1]) * 100 + int(listitem[2]) * 10 + int(listitem[3])
    else:
        print("Error, out of range.")
    print (listitem[0], ',', distitem)

    # Determine spin direction and change position

    print ("Current position: ", dialposition)
    if listitem[0] == 'L':
        dialposition = dialposition - distitem
    else:
        dialposition = dialposition + distitem
    print ("New position: ", dialposition)

    if dialposition == 0 and distitem < 100:
        onzero += 1

    # Check for value outside of 0 - 99

    if dialposition < 0 or dialposition > 99:
        while dialposition < 0 or dialposition > 99:
            if dialposition < 0:
                dialposition = dialposition + 100
#                if dialposition != 0:
                onzero += 1
                print ("Click left, new position actually: ", dialposition)
            elif dialposition > 99:
                dialposition = dialposition - 100
#                if dialposition != 0:
                onzero += 1
                print ("Click right, new position actually: ", dialposition)
    # Check for Position = 0
#    elif dialposition == 0:
#        onzero += 1
#        print ("Ended on zero")

    print ("Current count:", onzero)
    listposition += 1

print (onzero)
