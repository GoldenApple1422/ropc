import jwt
from cryptography.fernet import Fernet
import time
import os

ISSUER = 'AMian-WebApp'
VALID_FOR=600
PK_PATH = os.getenv("PRIVATE_KEY_PATH")
def generate_access_token(uid):
  # To Do: Generate JWT access token
  with open(PK_PATH,'r') as f:
    SECRET = f.read()

  token = jwt.encode(
    {
    "iss": ISSUER,
    "exp": time.time() + VALID_FOR,
    "uid": uid 
    },
    SECRET,
    algorithm="RS256"
  )
  return token

if __name__ == "__main__":
  # Simple test demo
  print(generate_access_token())