from collections import Counter

print("===== WORD COUNTER =====")

try:
    with open("sample.txt", "r") as file:

        text = file.read()

        words = text.lower().split()

        total_words = len(words)

        total_characters = len(text)

        word_frequency = Counter(words)

        print("\nTotal words:", total_words)

        print("Total characters:", total_characters)

        print("\nWord Frequency:")

        for word, count in word_frequency.items():
            print(word, ":", count)

except FileNotFoundError:
    print("Text file not found!")