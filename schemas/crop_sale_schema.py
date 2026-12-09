from pydantic import BaseModel, Field
from datetime import date, datetime
from decimal import Decimal
# table 5

class PostCropSaleRequest(BaseModel):
    
    
    #financial_year_id : int - derive from sale date
    crop_name : str
    sale_date : datetime # UI is mandaoty, in swagger api its taking from here| None = Field(default = datetime.now)
    quantity : Decimal
    unit : str | None = Field(default = "Kg")
    total_amount : Decimal
    description : str
    #created_by : str -derive from authenticated user
    is_deleted : bool | None = Field(default = False)

