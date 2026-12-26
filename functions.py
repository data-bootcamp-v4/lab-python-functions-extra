import string

def get_unique_list_f(lst):
    return list(set(lst))

def count_case_f(text):
    upper = 0
    lower = 0
    for char in text:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
    return upper, lower

def remove_punctuation_f(sentence):
    result = ""
    for char in sentence:
        if char not in string.punctuation:
            result += char
    return result

def word_count_f(sentence):
    return len(remove_punctuation_f(sentence).split())
