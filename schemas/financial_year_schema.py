from pydantic import BaseModel, Field


# this admin can create once
# Table 2
class PostFinancialYearRequest(BaseModel):
    
    year_name : str
    start_date : str
    end_date : str
    is_closed : str | None

