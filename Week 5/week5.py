# Study the vulnerable code sample in Python, Java, or JavaScript.

# Identify and explain the security flaw in detail.

# Provide a corrected secure version of the code.

# Explain how your fix addresses the vulnerability and improves security.

# Reference official OWASP materials for each vulnerability.
# Broken Access Control
# 1. 

#Original code
# The security flaw specifically Insecure Direct Object Reference. Since the code accesses the user ID in the URL, an attacker could just change that paramter in the URL 
# To any user ID & get a json string of the user in question without any authentication! Reference follows:
# https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html
app.get('/profile/:userId', (req, res) => { # don't put the user ID directly in the URL!
    User.findById(req.params.userId, (err, user) => {
        if (err) return res.status(500).send(err);
        res.json(user);
    });
});

#Updated Code
app.get('/profile', (req, res) => {
    if (!req.user) {
        return res.status(401).send("Authentication error");
    }

    User.findById(req.user.id, (err, user) => {
        if (err) return res.status(500).send(err);
        res.json(user);
    })
})

# The fix:
# The updated code I have provided removes the USER ID from the url parameter entirely & checks whether the user is authenticated
# If the user is authenticated & exists (should never be one without the other) it will return a json string of the user info
# Else it will throw an error "Authentication Error"

# 2. 

# Original code
# This flaw is very similar to #1 in that it accesses user ID in the URL directly. It provides no validation or authentication that the accessor is the user
# So an attacker could type any valid USER ID into the URL bar and get a dictionary of the user's profile in question. URL for reference:
# https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html
@app.route('/account/<user_id>') # don't put the user ID directly in the URL!
def get_account(user_id):
    user = db.query(User).filter_by(id=user_id).first()
    return jsonify(user.to_dict())

# Updated code
@app.route('/account')
@login_required
def get_account():

    user = db.query(User).filter_by(id=current_user.id).first()
    return jsonify(user.to_dict())

# The fix:
# This is essentially the same problem as #1, except it is written in Python rather than JS. 
# The fix is to require authentication, and also it doesn't pass the user ID as a parameter, rather it checks that the current_user ID is in the DB and returns that
# If you're not the current user (I.E. you are not authenticated) it will not return anything.

# Cryptographic Failures
# 3.

# Original Code
# This code uses deprecated MD5 hashing, and it provides only one hashing pass with no additional salting
# URL for reference:
# https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/
public String hashPassword(String password) throws NoSuchAlgorithmException {
    MessageDigest md = MessageDigest.getInstance("MD5");
    md.update(password.getBytes());
    byte[] digest = md.digest();
    return DatatypeConverter.printHexBinary(digest);
}

# Updated code
public String hashPassword(String password) throws NoSuchAlgorithmException {
    MessageDigest md = MessageDigest.getInstance("SHA-256");
    md.update(password.getBytes());
    byte[] digest = md.digest(
        password.getBytes(StandardCharsets.UTF_8));
    return DatatypeConverter.printHexBinary(digest);
}

# The fix
# This updated code simply replaces the MD5 with SHA-256 hashing with cryptographically more secure.

# 4.

# Original code
# This code snippet supplies a hash of a password in the insecure sha1 algorithm without salt
import hashlib

def hash_password(password):
    return hashlib.sha1(password.encode()).hexdigest()

# Updated code
import hashlib
import os

def hash_password(password):
    salt = os.urandom(16);

    key = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        10000
    )

    return salt.hex()

# The Fix
# Simply change the algorithm and add salt

# Injection
# 5.

# Original code
# This code allows the user to modify the SQL query, potentially exposing database operations and bypassing authentication

String username = request.getParameter("username");
String query = "SELECT * FROM users WHERE username = '" + username + "'";
Statement stmt = connection.createStatement();
ResultSet rs = stmt.executeQuery(query);

# Updated code

String username = request.getParameter("username");
String query = "SELECT * FROM users WHERE username = ?";
PreparedStatement stmt = connection.prepareStatement(query);
stmt.setString(1, username);

ResultSet rs = stmt.executeQuery();

# The Fix
# This code takes the query and uses a prepared statement to pass only the data we want in the query and reject invalid responses

# 6. 

# Original code
# This code trusts that users will input valid data, if malformed data or DB queries are input they will be run directly as entered
app.get('/user', (req, res) => {
    db.collection('users').findOne({ username: req.query.username }, (err, user) => {
        if (err) throw err;
        res.json(user);
    });
});

# Updated Code
app.get('/user', (req, res) => {
    const username = req.query.username;

    if (typeof username !== 'string' || username.length > 50) {
        return res.status(400).json({ error: 'Invalid Username' });
    }

    db.collection('users').findOne(
        { username: username },
        (err, user) => {
            if (err) {
                return res.status(500).json({ error: 'Server Error' });
            }
            res.json(user);
        }
    )
});

# The Fix
# The fix here validates that a properly formatted username (a string, less than 50 characters) is input, returns an error if otherwise
# And then searches the DB specifically for username fields and returns that username if it's found.

# Insecure Design
# 7.

# Original Code
# This code allows a user to change anybody's password if they have their email. It does nothing to verify the user's identity before allowing a password reset.
@app.route('/reset-password', methods=['POST'])
def reset_password():
    email = request.form['email']
    new_password = request.form['new_password']
    user = User.query.filter_by(email=email).first()
    user.password = new_password
    db.session.commit()
    return 'Password reset'

# Updated code
@app.route('/reset-ppassword', methods=['POST'])
def reset_password():
    token = request.form['token']
    new_password = request.form['new_password']

    user = validate_reset_token(token)

    if not user:
        return 'Invalid Token', 400

    user.password = hash_password(new_password)
    db.session.commit()

    return 'Password reset'

# The fix
# Send a token to the user's email to validate that they own it, if they have the wrong token it returns a 400 error

# Software and Data Integrity Failures
# 8.

# Original code
# This code allows potential supply chain attacks, if the CDN that hosts this library is compormised an attacker could insert malicious JavaScript into the 
# library and the user of it wouldn't know because they don't host the script locally.
<script src="https://cdn.example.com/lib.js"></script>

# Updated code
Content-Security-Policy:
    default-src 'self';
    script-src 'self' https://cdn.example.com;

# The fix
# Simply host the required code locally and use a content security policy to only allow libraries from your own servers and from known-trusted sources

# Server-Side Request Forgery
# 9.

# Original code
# This SSRF vulnerability allows input of any URL supplied by the user and returns that URl. So if you put in localhost (127.0.0.1) for example you may
# get access to internal network addresses
url = input("Enter URL: ")
response = requests.get(url)
print(response.text)

# Updated code
from urllib.parse import urlparse
import requests

ALLOWED DOMAINS = {"www.example.com" ...}
url = input("Enter URL: ").strip()

try:
    parsed = urlparse(url)

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS URLs are allowed.")

    if parse.hostname not in ALLOWED_DOMAINS:
        raise ValueError("Domain not allowed.")

    response = requests.get(url, timeout=5)
    response.raise_for_status()

    print(response.text)

    except Exception as e:
        print(f"Request blocked: {e}")

# The fix
# This updated code parses the data before submitting it, making sure it is submitted as HTTPS & that it is from a whitelisted domain
# And throws errors if it's from a disallowed domain or not submitted as HTTPS

# Identification and Authentication Failures
# 10.

# Original Code
# This code snippet appears to just check the inputted password against a plaintext password in a database
# This is insecure because any breach of that database could expose the login credentials of every user
# https://top10.owasp.org/2025/A07_2025-Authentication_Failures/
if (inputPassword.equals(user.getPassword())) { 
    // Login success
}

# Updated code
String hash = hashPassword(inputPassword);

if (hash.equals(user.getPassword())) {
    // Login success
};

# The fix
# This updated code simply compares a hash of the password with the hash in the database