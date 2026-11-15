# A simple substitution cipher for encrypting simple messages.

# The alphabet split by commas (,) 
alphabet = "a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"
temp = alphabet.rsplit(",")

# placeholder arrays
unicode = []
caeser = []
parts = []


inputString = input("Enter a string to encrypt: ")

# Prints the original message
print("Original message: " + inputString)

# The following for loop takes the inputString, converts it to ASCII unicode
# characters & appends it to an array 
for char in inputString:
    if char == '/s':
        unicode.append(ord(' '))
    else:
        unicode.append(ord(char))

# This loop reads the above loop & adds 1 to each unicode character which makes
# a simple substitution cipher. the character 32 is a space, so spaces are preserved
for char in unicode:
    if char == 32:
        caeser.append(chr(char))
    else:
        char += 1
        caeser.append(chr(char))

# joins the characters in an array to a blank string, creating a string from the characters
encryptedMessage = "".join(caeser)

# prints the encrypted message
print("Encrypted message: " + encryptedMessage)

