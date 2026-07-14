"""
PROJECT: message encoder🔒 & decoder🔑
DESCRIPTION:
  a security utility designed to encode a plain text message into
  secret,unreadable cipher text.if you want to decode the message'
  just select the decode option and paste your text,and it wll 
  decode it back to their origonal form.
  it is perfect for protecting message privacy..
"""
# This program can encode or decode a full paragraph or multiple lines

# Ask user what they want to do
option = input("Press 1 to encode or 2 to decode: ")

# If user wants to encode the text
if option == '1':
    text = input("Enter your text:\n")   # Take input from user (can be multiple lines)
    words = text.split()                 # Split the text into words
    coded_words = []                     # Empty list to store encoded words

    for word in words:                   # Loop through each word
        if len(word) > 3:                # If the word has more than 3 letters
            # Move first letter to the end and add abc...thgft
            new_word = "abc" + word[1:] + word[0] + "thgft"
        else:                            # If the word has 3 or fewer letters
            # Just reverse the word
            new_word = word[::-1]
        coded_words.append(new_word)     # Add the new encoded word to the list

    # Join all the words back into one sentence
    print("\nEncoded message:")
    print(" ".join(coded_words))

# If user wants to decode the text
elif option == '2':
    text = input("Enter the encoded text:\n")  # Take input text
    words = text.split()                       # Split into words
    decoded_words = []                         # List to store decoded words

    for word in words:
        # If the word looks like an encoded one (starts with abc, ends with thgft)
        if len(word) > 8 and word.startswith("abc") and word.endswith("thgft"):
            # Remove abc and thgft
            core = word[3:-5]
            # Move last letter back to front
            new_word = core[-1] + core[:-1]
        else:
            # If it’s short, just reverse it back
            new_word = word[::-1]
        decoded_words.append(new_word)

    # Join words back into one sentence
    print("\nDecoded message:")
    print(" ".join(decoded_words))

# If user presses something else
else:
    print("Invalid option. Please press 1 or 2.")
