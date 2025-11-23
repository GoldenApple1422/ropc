import jwt
from cryptography.fernet import Fernet
import time

ISSUER = 'AMian-WebApp'
SECRET='super-secret'
VALID_FOR=600

def generate_access_token(uid):
  # To Do: Generate JWT access token
  token = jwt.encode(
    {
    "iss": ISSUER,
    "exp": time.time() + VALID_FOR,
    "uid": uid 
    },
    SECRET
  )
  return token

if __name__ == "__main__":
  # Simple test demo
  print(generate_access_token())