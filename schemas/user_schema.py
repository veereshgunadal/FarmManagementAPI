from pydantic import BaseModel, Field

# Table 1
class PostUserRequest(BaseModel):
    username : str
    password : str
    name : str
    role : str
    created_at : str | None

