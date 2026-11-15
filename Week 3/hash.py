# required import
import hashlib

# While statement just allows the user to do the hashing over and over again if necessary
while True:
    # input listens for whether the user wants to hash a file or just type in a string 
    userChoice = input("Do you want to hash a text file or a string? ")
    # file hashing allows the user to specify the destination of a text file
    if userChoice.upper() == "FILE":
        hash = hashlib.new('sha256')
        file = open(input("Type the path to the file: "))
        content = file.read()
        print("The coontent of your file was: " + content)
        fileByte = content.encode()
        # file is open, read and converted to bytes and used to update the hashlib object
        hash.update(fileByte)
        # prints out the hash digest & hexidigest
        print("Hash output is: ")
        print(hash.digest())
        print(hash.hexdigest())
        file.close()
        
    # The user input string is converted to bytes and hashed then printed
    elif userChoice.upper() == "STRING":
        hash = hashlib.new('sha256')
        inputString = input("Write a string to be hashed: ")
        # encodes the user string to bytecode & updates the hash object
        byteString = inputString.encode()
        hash.update(byteString)
        print(hash.digest())
        print(hash.hexdigest())
        
    # input validation
    else:
        print("Invalid entry.")

# Note all test hashes were validated with the below URL:
# https://codebeautify.org/sha256-hash-generator



