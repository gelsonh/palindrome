# Palindrome Algorithm
from services.reverse_string import reverse_string


def palindrome(word):

    word = word.strip().lower()

    if not word:
        return "Please enter some text."

    palindrome_result = reverse_string(word)

    if palindrome_result == word:
        return "It's a Palindrome"
    else:
        return "It's not a Palindrome"
