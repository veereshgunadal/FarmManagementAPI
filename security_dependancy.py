from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from security import verify_access_token

bearer_schema = HTTPBearer()

def get_authenticated_user(credentials : HTTPAuthorizationCredentials = Depends(bearer_schema)):
    token = credentials.credentials
    try:
        user_id, role = verify_access_token(token)
    except:
        raise HTTPException(status_code = 401, detail = "Invalid token")
    return (user_id, role)