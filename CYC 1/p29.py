import string

def charCount(file_path):
    numWords = 0
    numSentences = 0
    numUpper = 0
    numLower = 0
    numSpecial = 0

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()

            # Count words
            words = text.split()
            numWords = len(words)

            # Count sentences
            sentence_endings = {'.', '!', '?'}
            numSentences = sum(1 for char in text if char in sentence_endings)

            # Count character types
            for char in text:
                if char.isupper():
                    numUpper += 1
                elif char.islower():
                    numLower += 1
                elif char in string.punctuation or (not char.isalnum() and not char.isspace()):
                    numSpecial += 1

        print(f"Number of words: {numWords}")
        print(f"Number of sentences: {numSentences}")
        print(f"Number of uppercase letters: {numUpper}")
        print(f"Number of lowercase letters: {numLower}")
        print(f"Number of special characters: {numSpecial}")

    except FileNotFoundError:
        print(f"File '{file_path}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# File name to check
file_path = 'sampletext.txt'
charCount(file_path)