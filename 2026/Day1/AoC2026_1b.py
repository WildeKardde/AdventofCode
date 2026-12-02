## Advent of Code, Day 1, Challenge 2
## Using the same input list, identify the three least most common IDs
## Multiply those IDs together and answer with the result
## Practice result is 193050

## Variables
listofIDs = []
IDLib = {}
LastID = 99999
LastCount = 99999
SecondLastID = 99999
SecondLastCount = 99999
ThirdLastID = 99999
ThirdLastCount = 99999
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
#    if IDCount > FirstCount:
#        ThirdCount = SecondCount
#        ThirdID = SecondID
#        SecondCount = FirstCount
#        SecondID = FirstID
#        FirstID = IDNum
#        FirstCount = IDCount
#    elif IDCount > SecondCount:
#        ThirdID = SecondID
#        ThirdCount = SecondCount
#        SecondCount = IDCount
#        SecondID = IDNum
#    elif IDCount > ThirdCount:
#        ThirdID = IDNum
#        ThirdCount = IDCount
#    else:
#        break

    if IDCount < LastCount:
        ThirdLastCount = SecondLastCount
        ThirdLastID = SecondLastID
        SecondLastCount = LastCount
        SecondLastID = LastID
        LastID = IDNum
        LastCount = IDCount
    elif IDCount < SecondLastCount:
        ThirdLastID = SecondLastID
        ThirdLastCount = SecondLastCount
        SecondLastCount = IDCount
        SecondLastID = IDNum
    elif IDCount < ThirdLastCount:
        ThirdLastID = IDNum
        ThirdLastCount = IDCount



print (LastID, SecondLastID, ThirdLastID)

Total = LastID * SecondLastID * ThirdLastID

print ("Multiplied IDs: ", Total)


