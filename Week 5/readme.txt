1. 

The security flaw specifically Insecure Direct Object Reference. Since the code accesses the user ID in the URL, an attacker could just change that paramter in the URL 
To any user ID & get a json string of the user in question without any authentication!

The fix:
The updated code I have provided removes the USER ID from the url parameter entirely & checks whether the user is authenticated
If the user is authenticated & exists (should never be one without the other) it will return a json string of the user info
Else it will throw an error "Authentication Error"

2.


Original code
This flaw is very similar to #1 in that it accesses user ID in the URL directly. It provides no validation or authentication that the accessor is the user
So an attacker could type any valid USER ID into the URL bar and get a dictionary of the user's profile in question. 

The fix:
This is essentially the same problem as #1, except it is written in Python rather than JS. 
The fix is to require authentication, and also it doesn't pass the user ID as a parameter, rather it checks that the current_user ID is in the DB and returns that
If you're not the current user (I.E. you are not authenticated) it will not return anything.

3.

Original Code
This code uses deprecated MD5 hashing, and it provides only one hashing pass with no additional salting

The fix:
This updated code simply replaces the MD5 with SHA-256 hashing with cryptographically more secure.

4.

Original code:
This code snippet supplies a hash of a password in the insecure sha1 algorithm without salt

The fix:
Simply change the algorithm and add salt.

5. 

Original code:
This code allows the user to modify the SQL query, potentially exposing database operations and bypassing authentication

The fix:
This code takes the query and uses a prepared statement to pass only the data we want in the query and reject invalid responses.

6. 

This code trusts that users will input valid data, if malformed data or DB queries are input they will be run directly as entered

The fix:
The fix here validates that a properly formatted username (a string, less than 50 characters) is input, returns an error if otherwise, and then searches the DB specifically for username fields and returns that username if it's found.

7.
This code allows a user to change anybody's password if they have their email. It does nothing to verify the user's identity before allowing a password reset.

The fix:
Send a token to the user's email to validate that they own it, if they have the wrong token it returns a 400 error

8. 

This code allows potential supply chain attacks, if the CDN that hosts this library is compromised an attacker could insert malicious JavaScript into the 
library and the user of it wouldn't know because they don't host the script locally.

The fix:
Simply host the required code locally and use a content security policy to only allow libraries from your own servers and from known-trusted sources

9.

This SSRF vulnerability allows input of any URL supplied by the user and returns that URl. So if you put in localhost (127.0.0.1) for example you may get access to internal network addresses

The fix:
This updated code parses the data before submitting it, making sure it is submitted as HTTPS & that it is from a whitelisted domain and throws errors if it's from a disallowed domain or not submitted as HTTPS

10:
This code snippet appears to just check the inputted password against a plaintext password in a database. This is insecure because any breach of that database could expose the login credentials of every user

The fix:
This updated code simply compares a hash of the password with the hash in the database
