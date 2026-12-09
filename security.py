from jose import jwt, JWTError
from datetime import datetime, timezone,timedelta

ALGORITHM = "HS256"
SECRET_KEY = "abc"
TOKEN_EXPIRE_IN_MINUTES = 3600

def create_access_token(user_id, role):
    exp = datetime.now(timezone.utc) + timedelta(TOKEN_EXPIRE_IN_MINUTES)

    jwt_payload = {"user_id" : user_id, "role": role}
    jwt_payload.update({"exp" : exp})
    access_token = jwt.encode(jwt_payload, SECRET_KEY, algorithm = ALGORITHM)
    return access_token

def verify_access_token(token):
    jwt_payload = jwt.decode(token, SECRET_KEY, algorithms = ALGORITHM)
    user_id = jwt_payload["user_id"]
    role = jwt_payload["role"]
    return (user_id, role)