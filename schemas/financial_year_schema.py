from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import datetime, date


# this admin can create once
# Table 2
class PostFinancialYearRequest(BaseModel):
    
    year_name : str
    start_date : date
    end_date : date
    is_closed : bool | None = Field(default = False)

