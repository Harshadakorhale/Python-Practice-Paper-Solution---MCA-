def reverse_each_word(s):
    words = s.split()
    rev_words = []

    for w in words:
        rev_words.append(w[::-1])

    return " ".join(rev_words)

# Function call
string = input("Enter a string: ")
print("Result:", reverse_each_word(string))
