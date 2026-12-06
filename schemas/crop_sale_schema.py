from pydantic import BaseModel, Field
# table 5

class PostCropSaleRequest(Base<odel):
    
    
    financial_year_id : int
    crop_name : str
    sale_date : str | None = Field(default = datetime.now())
    quantity : str
    unit : str | None = Field(default = "Kg")
    total_amount : Decimal
    description : str
    created_by : str
    is_deleted : bool | None

