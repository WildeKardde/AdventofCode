## Advent of Code 2025, Day 1, Challenge 2 - Start from Scratch
## Need to confirm count scenario; is it only when passing zero, or anytime zero is reached?
## How to deal with reaching zero on a modification so that zero doesn't count?

inputlist = []
listposition = 0
zerocount = 0
startposition = 50
currentposition = startposition

for line in open("practice_1.dat"):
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

    if listitem[0] == 'L':
        currentposition -= distitem
    elif listitem[0] == 'R':
        currentposition += distitem

    print (currentposition)

    if currentposition == 0:
        zerocount += 1
    elif currentposition < 0:
        while currentposition < 0:
            currentposition += 100
            zerocount += 1
            print ("Below zero, new count is: ", currentposition)
    elif currentposition > 99:
        while currentposition < 99:
            currentposition -= 100
            zerocount += 1

    listposition += 1

print ("Final tally: ", zerocount)

