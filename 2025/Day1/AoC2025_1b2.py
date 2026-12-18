## Advent of Code 2025, Day 1, Challenge 2 - Start from Scratch
## Need to confirm count scenario; is it only when passing zero, or anytime zero is reached?
## How to deal with reaching zero on a modification so that zero doesn't count?

## Practice result is 6, live result is 6228

inputlist = []
listposition = 0
zerocount = 0
startposition = 50
currentposition = startposition

#for line in open("practice_1.dat"):
for line in open("live.dat"):
    inputlist.append(line.strip())

print (inputlist)
print ("Current position: ", currentposition)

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

    startposition = currentposition
    if listitem[0] == 'L':
        currentposition -= distitem
#        if currentposition < 0:
#            zerocount += 1
#            print ("Passed Zero!")
    elif listitem[0] == 'R':
        currentposition += distitem
#        if currentposition > 99:
#            zerocount += 1
#            print ("Passed Zero!")

    print ("\nCurrent count: ", zerocount, "New position: ", currentposition)

    if currentposition == 0:
        zerocount += 1
        print ("On Zero!")
    elif currentposition < 0:
        while currentposition < 0:
            currentposition += 100
            if startposition != 0:
                zerocount += 1
            print ("Below zero, new count is: ", currentposition)
    elif currentposition > 99:
        while currentposition > 99:
            currentposition -= 100
            if startposition != 0:
                zerocount += 1
            print ("Above 100, new count is: ", currentposition)
    listposition += 1

print ("Final tally: ", zerocount)

