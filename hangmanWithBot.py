import copy
import os

#fetch words
wordList = open("words.txt","r")
wordList = wordList.readlines()
wordList = [x[:len(x)-1].lower() for x in wordList]

word = [0 for x in range(0,int(input("Enter length: ")))]
guess = ["_" for x in word]
positions = [x for x in range(0,len(word))]
guessCount = 0

#remove words without the length
wordList = [x for x in wordList if len(x) == len(word)]

#get frequency of each letter in possible words
while "_" in guess:
    print("".join(guess))
    letterFrequency = [[0 for y in range(0,26)] for x in word]

    for x in wordList:
        for y in positions:
            letterFrequency[y][ord(x[y])-97] += 1

    #get most common word
    letterSum = [sum([letterFrequency[x][y] if "abcdefghijklmnopqrstuvwxyz"[y] not in guess else 0 for x in range(0,len(word))]) for y in range(0,26)]

    maximumPosition = 0

    for x in range(0,26):
        if max(letterSum) == letterSum[x]:
            guessTry = "abcdefghijklmnopqrstuvwxyz"[x]
            break
    
    correct = input(f"Is {guessTry} in your word? ")
    if correct == "Y":
        guess = [x for x in input("")]


    if correct == "Y":
        x = 0
        while x < len(wordList):
            popped = False
            for y in range(0,len(word)):
                if guess[y] == "_":
                    if wordList[x][y] == guessTry:
                        wordList.pop(x)
                        popped = True
                        break
                elif guess[y] == guessTry:
                    if wordList[x][y] != guessTry:
                        wordList.pop(x)
                        popped = True
                        break
            if not popped:
                x += 1

    else:
        wordList = wordList = [x for x in wordList if guessTry not in x]
        guessCount += 1

print(f"Guessed {''.join(guess)} in {guessCount} incorrect tries")