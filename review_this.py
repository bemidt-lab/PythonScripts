def count_words_in_text():
    # TODO: Count and return the number of words in a given text. For example, word_count("Learning Python is fun") should return 4.
    text = ("Learning Python is Fun")
    words = len(text.split())
    return words

word_count = count_words_in_text()
print(word_count)

#this is more efficient and allows for the variable to be passed in as an argument instead of hard coding it into the function.
def count_words_in_text(text):
    word_list = text.split()
    return len(word_list)

word_count = count_words_in_text("Learning Python is fun")
print(word_count)