from jose import jwt
from datetime import datetime, timedelta, timezone
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')

def generateToken(emailid: str, role: str):
    expire = datetime.now(timezone.utc) + timedelta(days=1)
    payload = {
        "sid": emailid,
        "rid": role,
        "exp": expire
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def validateToken(token: str):
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return {"sid": decoded["sid"], "rid": decoded["rid"]}
    except:
        return None