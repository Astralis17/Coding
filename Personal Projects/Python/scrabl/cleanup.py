# import aTools
wordList = []
cleanedList = []
numbers = [0,1,2,3,4,5,6,7,8,9]
forbidden = ["&","/"]
with open("./wordset.txt", "r") as wordFile:
        wordList = wordFile.readlines()

for word in wordList:
        cleanedList.append(word.lower())
        
        

with open("./wordset-lowercase.txt","w") as newWordFile:
        newWordFile.writelines(cleanedList)