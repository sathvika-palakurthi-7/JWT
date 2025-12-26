
# this is the heart of jwt
# this code creates a jwt access token after a user successfully logs in
from datetime import datetime,timedelta
# time delta it adds min,hours,days we need time delta becasue jwt tokens must expire
from jose import jwt

# A Python library used for JWT (JSON Web Token) operations
# It helps us:
# Create tokens
# Sign tokens
# Decode tokens
# Verify tokens

# jwt it is a module inside the jose package 
SECRET_KEY="mysecretkey"
# secrete key is a private key known only to the server 
ALGORITHM="HS256"
# it is teh algo used to sign the jwt the same key is used for signing and verifiying
ACCESS_TOKEN_EXPIRE_MINUTES = 15
# we need expiery time to improve security and prevents stolen tokens from begin used forever 

def create_access_token(data:dict):
    # copying the input data because to avoid modifying
    to_encode=data.copy()
    # calcluate the exact time when the tokens should expire 
    # utc= it wroks acrross contires ,to avoid timezone bugs
    expire=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp":expire})
    # exp- it is a standard jwt claim ,it adds expiry  info the playload
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
#     Payload is converted to JSON
# Payload is base64 encoded
# Payload is signed using SECRET_KEY
# A JWT string is generated
    return encoded_jwt

                            