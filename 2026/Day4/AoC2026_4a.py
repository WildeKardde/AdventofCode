## Advent of Code, Day 4, Challenege 1
## Need to repair shipping containers barcodes to track down parabolas
## Using list of barcodes (puzzle input); each line represents a single barcode
## Barcode consists of an ordered list of any six colours (r, o, y, g, b, v)
## When a colour cannot be determined, given as '?' instead.
## Give the shortest sequence of instructions possible, repeating per colour
## Instructions are cleared after barcode is produced of a desired length
## Practice 1 result: rgb, 3 instructions, repeats to get rgbrgbrgbr
## '?' can be replaced with any colour, so ?rv can be printed with:
## Instructions vr, 2 instructions, to give vrv
## Practice Line 1: rgb, 3 instructions -> rgbrgbrgbr
## Practice Line 2: vr, 2 instructions -> vrv (?rv)
## Practice Line 3: ovyvo, 5 instructions -> ovyvoovy (o??v???y)
## Practice Line 4: bvbg, 4 instructions -> bvbgbvbg (??bg?v??)
## Practice Line 5: b, 1 instruction -> bbbbbbbb (??b?????)
## Practice line 6: r, 1 instruction -> rrr (???)
## Submit answer of total number of instructions (3+2+5+4+1+1 = 16)

def frequencycount(inputlist):
    index = 0
    outputvalue = []
    output = {}
    while index < len(inputlist):
        outputchar = inputlist[index]
        if outputchar in output:
            output[outputchar] += 1
        else:
            output[outputchar] = 1
        index += 1
    return output

def noquestions(inputlist, frequencycount):
    print ("This line has no questionable parts")
    return len(frequencycount)

def mixedbag(inputlist, frequencycount):
    print ("This line has both questions and known portions")
    return len(frequencycount)

## Function to compare a possible solution to the goal list

def compare(sourcelist, goallist):
    print ("This is where we compare possible solutions to the broken line")
    sourceindex = 0
    goalindex = 0
    matching = 0
    while goalindex < len(goallist):
        if sourcelist[sourceindex] == goallist[goalindex] or goallist[goalindex] == '?':
            matching += 1
            sourceindex += 1
            goalindex += 1
        if sourceindex == len(sourceindex):
            sourceindex = 0
        if matching == len(sourcelist):
            break
    return sourcelist

## Initialize Variables
brokenbarcodes = []
brokenline = []
barcodeindex = 0
instructions = 0

## Import Data
with open("practice_1.dat") as file:
#with open("live.dat") as file:
    for line in file:
        brokenbarcodes.append(line.strip())
while barcodeindex < len(brokenbarcodes):
    brokenbarcodes[barcodeindex] = list(brokenbarcodes[barcodeindex])
    barcodeindex += 1

## Verify input conversion
print ("Full data after list conversion: ", brokenbarcodes)

## Reset
barcodeindex = 0

## Get frequency count for each line and compare to obvious instruction lengths
while barcodeindex < len(brokenbarcodes):
    brokenline = brokenbarcodes[barcodeindex]
    print ("Current line being worked on: ", brokenline)
    barcodeindex += 1
    linefreq = frequencycount(brokenline)
    print (linefreq)
    if '?' not in linefreq:
        instructionsadd = noquestions(brokenline, linefreq)
        instructions += instructionsadd
        print ("Instructions added: ", instructionsadd)
    elif linefreq['?'] == len(brokenline) or linefreq['?'] == len(brokenline) - 1:
        print ("Line frequency shows only one instruction")
        print ("Instructions added: 1")
        instructions += 1
    else:
        instructionsadd = mixedbag(brokenline, linefreq)
        instructions += instructionsadd
        print ("Instructions added: ", instructionsadd)
print ("Instruction count: ", instructions)

