###  Advent of Code, 2026
###  Day 1, 1st Challenge
###  Identify 3 most used IDs from input
###  Multiply those 3 ID's with each other to determine answer
###  Practice input answer is: 186276

## Variables
listofIDs = []
IDLib = {}
FirstID = 0
FirstCount = 0
SecondID = 0
SecondCount = 0
ThirdID = 0
ThirdCount = 0
IDCount = 0
IDVal = 0


## Get input
#with open("practice.dat") as file:
with open("live.dat") as file:
    for line in file:
        listofIDs.append(line.strip())

print (listofIDs)

# Convert Input into Library and count

for ident in listofIDs:
    ident = int(ident)
    if ident in IDLib:
        IDLib[ident] += 1
    else:
        IDLib.update({ident: 1})

print (IDLib)

# Determine three IDs that appear most often
# Compare count amounts in libraries

i = 0
MaxID = len(IDLib)

# while i < MaxID:
#    print (IDLib[i])
#     if IDLib[i] < ThirdID:
#         i += 1
#     elif IDLib[i] < SecondID:
#         ThirdID = SecondID
#         SecondID = IDLib[i]
#         i += 1
#     else:
#         ThirdID = SecondID
#         SecondID = FirstID
#         FirstID = IDLib[i]
#         i += 1

for IDNum in IDLib:
    print (IDNum)
    IDCount = IDLib[IDNum]
    print (IDCount)
    if IDCount > FirstCount:
        ThirdCount = SecondCount
        ThirdID = SecondID
        SecondCount = FirstCount
        SecondID = FirstID
        FirstID = IDNum
        FirstCount = IDCount
    elif IDCount > SecondCount:
        ThirdID = SecondID
        ThirdCount = SecondCount
        SecondCount = IDCount
        SecondID = IDNum
    elif IDCount > ThirdCount:
        ThirdID = IDNum
        ThirdCount = IDCount
#    else:
#        break

print (FirstID, SecondID, ThirdID)

Total = FirstID * SecondID * ThirdID

print ("Multiplied IDs: ", Total)


