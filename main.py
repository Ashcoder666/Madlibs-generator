
with open("story.txt","r") as file:
    story = file.read()

initial_index = -1
word_start= "{"
word_end="}"
madlibs_words = set()
userValDic = {}

for index,char in enumerate(story):
    if char == word_start :
        initial_index = index

    if char == word_end :
        word = story[initial_index:index+1]
        madlibs_words.add(word)
        initial_index = -1


for i in madlibs_words:
    userInput = input(f"Please enter word for this {i} : ")
    userValDic[i] = userInput


# print(userValDic)

for i in userValDic:
    story = story.replace(i,userValDic[i])

print(story)
