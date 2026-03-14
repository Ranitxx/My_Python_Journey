#Write a Python program to take a sentence from the user, split it into words (list),
#convert the list into a tuple, and then create a dictionary where keys are words and values are their lengths

sentence=input("Enter a sentence: ")
words_list=sentence.split()
print("List of  words:",words_list)
words_tuple=tuple(words_list)
print("Tuple of words:",words_tuple)
word_length_dict={}
for word in words_tuple:
    word_length_dict[word]=len(word)
print("Dictionary  of words and their lengths:",word_length_dict)
