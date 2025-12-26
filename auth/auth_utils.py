# this is for handling passwords
# This code converts plain passwords into secure hashed passwords and checks passwords during login.

from passlib.context import CryptContext
# passlib is a password hahsing library it handles secure hahsing,salitng,verification

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# CryptContext it is a configuration obj it tells passlib which algorothm to use and how to verify pws
# schemes=[bcrypt]=it is a very secure hashing alogo  designed specificaaly for pws]

def hash_password(password: str):
    return pwd_context.hash(password)
# hash_password(password: str) converts the palinpw into hashed pw




def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)
# verify_password(plain_password, hashed_password):used duringlogin checks if the entered pw is correctHashes plain_password again
# Hashes plain_password again
# Compares it with hashed_password