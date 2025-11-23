import jwt
import cryptography
import time
import os
ISSUER = '[Your Issuer]'
LIFE_SPAN = 600 # 10 minutes
PK_PATH = os.getenv("PUBLIC_KEY_PATH")

def verify_access_token(token):
  with open(PK_PATH, 'r') as f:
    SECRET = f.read()
  try:
    decoded = jwt.decode(token, SECRET, algorithms="RS256")
    return decoded
  except (jwt.InvalidTokenError, jwt.ExpiredSignatureError):
    return False


if __name__ == "__main__":
  print(verify_access_token("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJlbGxpZS1hdXRoLXNlcnZlciIsImV4cCI6MTc2Mjc5Nzc0OS4zMDM3ODk0fQ._aH13RjQjRZ2C0gl3ryNSmQf4qcBNklAwTUh6JDLKWI"))

