from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import datetime

# Table 6
class PostLandDevelopmentRequest(BaseModel):

    
    #category_id : int -derive from category expense db from category name
    category_name : str
    description : str
    expense_date : datetime
    amount : Decimal
    # created_by : str - dervice from user db
    is_deleted : bool | None = Field(default = False)
