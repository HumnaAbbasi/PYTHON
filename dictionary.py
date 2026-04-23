#word count 
sentence = "humna maira hajra maira humna hajra"
words = sentence.split()
dictionary={}
for item in words:
    if item in dictionary:
         dictionary[item] = dictionary[item] + 1
    else: 
         dictionary[item] = 1

print(dictionary)