import random
import os
from nltk.corpus import wordnet

#fetch words
wordList = open("words.txt","r")
wordList = wordList.readlines()

while True:
    while True:
        seed = random.randint(0,len(wordList)-1)
        word = wordList[seed][:len(wordList[seed])-1]
        word = word.lower()
        meaning = wordnet.synsets(word)
        if meaning == "":
            wordList.pop(seed)
        else:
            break
    
    #main game
    end = False
    guesses = []
    for x in word:
        guesses.append("_")
    while not end:
        buffer = ""
        for x in guesses:
            buffer = buffer + x
        
        print(buffer)

        while True:
            guess = input()
            if len(guess) == 1:
                break
        
        for x in range(0,len(word)):
            if word[x:x+1] == guess:
                guesses[x] = word[x:x+1]
        
        os.system('cls')
        
        end = True
        for x in guesses:
            if x == "_":
                end = False

    #write out incorrect words
    f = open("words.txt","w")
    for x in wordList:
        f.writelines(f"{x}")
    f.close()

    print(word)