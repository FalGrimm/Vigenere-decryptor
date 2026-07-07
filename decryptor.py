from pathlib import Path

def decrypt(file, abc):
    """
        Decrypt a Vigenère ciphered file using the provided key and alphabet.

        Input:
        - file: the name of the encrypted file
        - abc: the alphabet to use for decryption

        Output:
        - Writes the decrypted text to a new file in the "decrypted" directory.
    """


    # Read key and text from the encrypted file
    f = open(file, "r", encoding="utf-8")
    key = f.readline().strip()
    text = f.read().strip()
    f.close()

    # Decrypt the cipher text using the Vigenère cipher algorithm
    decrypted = ""
    key_length = len(key)
    key_index = 0

    for char in text:
        if char in abc:
            # Find the index of the character in the alphabet
            char_index = abc.index(char)

            # Find the index of the corresponding character in the key
            key_char = key[key_index].lower()
            key_index_in_abc = abc.index(key_char)

            # Decrypt the character using the Vigenère formula
            decrypted_index = (char_index - key_index_in_abc) % len(abc)
            decrypted += abc[decrypted_index]

            # Move to the next character in the key
            key_index = (key_index + 1) % key_length
        
        elif char in abc.upper():
            # Handle uppercase characters
            char_index = abc.index(char.lower())

            key_char = key[key_index].lower()
            key_index_in_abc = abc.index(key_char)

            decrypted_index = (char_index - key_index_in_abc) % len(abc)
            decrypted += abc[decrypted_index].upper()
            
            key_index = (key_index + 1) % key_length

        else:
            # If the character is not in the alphabet, keep it unchanged
            decrypted += char

    # Write the decrypted text to a new file
    filename = Path(file).name  # Get the filename without the directory
    f = open("decrypted/" + filename, "w", encoding="utf-8")
    f.write(decrypted)
    f.close()