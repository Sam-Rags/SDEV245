# Accepts user input (e.g., a message or file)
# Hashes the input using SHA-256 to ensure integrity
# Encrypts the input using symmetric encryption (e.g., AES)
# Decrypts the content and verifies its integrity via hash comparison

from cryptography.fernet import Fernet
from getpass import getpass
import hashlib
from hashlib import blake2b
from hmac import compare_digest

while True:
    key = Fernet.generate_key()
    cipher = Fernet(key)
    userInput = input("Type FILE to encrypt a file or STRING to encrypt a string: ")

    if userInput.upper() == "FILE":
        userHash = hashlib.new('sha256')
        userFile = open(input("Enter the path to the file: "))
        fileContents = userFile.read()
        print("Original file content: " + fileContents)
        fileAsBytes = fileContents.encode("utf-8")

        fileHash = userHash.update(fileAsBytes)
        
        print("file hash: ")
        print(userHash.hexdigest())

        encrypted = cipher.encrypt(fileContents.encode())
        encryptedAsBytes = encrypted.decode("utf-8")
        print("Encrypted file output: " + encryptedAsBytes)
        decrypted = cipher.decrypt(encryptedAsBytes)
        print("Decrypted content: " + decrypted.decode('utf-8'))
        print("Content matches: ")
        print(decrypted.decode('utf-8') == fileContents)
        

    elif userInput.upper() == "STRING":
        userHash = hashlib.new('sha256')
        userInput = input("Type your string, press RETURN to finish: ")

        encoded = userInput.encode()
        stringHash = userHash.update(encoded)
        print("String hash: " + userHash.hexdigest())

        encrypted = cipher.encrypt(userInput.encode())
        print("Encoded string: " + encrypted.decode('utf-8'))
        decrypted = cipher.decrypt(encrypted)
        print("Decoded string: " + decrypted.decode('utf-8'))
        decodedStringHash = userHash.update(decrypted)
        print("Decoded string hash: " + decodedStringHash)
        # print("Do they match? " + decrypted.decode('utf-8') == userInput)

    else:
        print("Invalid entry.")