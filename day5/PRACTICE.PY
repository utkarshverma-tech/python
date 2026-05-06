#  Write a program to create a dictionary of Hindi words with values as their English 
# translation. Provide user with an option to look it up! 
hindi_dict = {
    "namaste": "hello",
    "paani": "water",
    "dost": "friend",
    "shukriya": "thank you",
    "kitab": "book"
}
word = input("Enter a Hindi word to translate: ")
print(hindi_dict[word])