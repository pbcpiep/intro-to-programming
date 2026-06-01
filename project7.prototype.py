def count_letters(sentence):
    # Convert the sentence to lowercase
    sentence = sentence.lower()

    # Initialize an array to store the count of each letter
    letter_counts = [0] * 26

    # Goes through each character in the sentence
    for char in sentence:
        # Check if the character is a lowercase letter
        if 'a' <= char <= 'z':
            # Increment the count for the corresponding letter
            letter_counts[ord(char) - ord('a')] += 1

    # Prints the count of letters for whole alphabet
    print("Letter counts:")
    for i in range(26):
        print(f"{chr(ord('a') + i)}: {letter_counts[i]}")
    # searches for the popular letter
    popular_letter_range= 0
    # checks to see if there is a tie between popular letters
    for i in range(1, 26):
        if letter_counts[i] > letter_counts[popular_letter_range]:
            popular_letter_range = i

    most_common_letter = chr(ord('a') + popular_letter_range)

    print(f"The most commonly occurring letter is: {most_common_letter}")
    

    #Checks entire string to see if every letter was used at all in the sentence
    used_letters = [chr(ord('a') + i) for i in range(26) if letter_counts[i] > 0]

    if len(used_letters) == 26:
        print("The sentence used every letter at least once.")
    else:
        missing_letters = [letter for letter in 'abcdefghijklmnopqrstuvwxyz' if letter not in used_letters]
        print(f"The sentence did not use the following letters: {', '.join(missing_letters)}")
    # Prompt the user for a sentence
user_sentence = input("Enter a sentence: ")
    # Call the function to count letters and provide the results
count_letters(user_sentence)
