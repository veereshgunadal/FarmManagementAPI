from pydantic import BaseModel, Field

# Table 6
class PostLandDevelopmentRequest(BaseModel):

    
    category_id : int
    description : str
    expense_date : str | None = Field(default = datetime.now())
    amount : decimal
    created_by : str
    is_deleted : bool
