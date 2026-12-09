from pydantic import BaseModel, Field
from datetime import datetime

# Table 1
class PostUserRequest(BaseModel):
    username : str
    password : str
    name : str
    role : str
    created_at : datetime | None = Field(default = datetime.now)

class PostUserLogin(BaseModel):
    user_id : int
    password : str
    role : str

