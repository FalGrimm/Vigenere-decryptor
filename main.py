from pathlib import Path

from decryptor import decrypt

# Define the alphabet to be used for decryption
abc = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"

dir_path = Path('encrypted')

files = [f for f in dir_path.iterdir() if f.is_file()]

# Call the decrypt function with the specified file and alphabet
for file in files:
    decrypt(file, abc)