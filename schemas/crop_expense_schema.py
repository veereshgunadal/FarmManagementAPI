from pydantic import BaseModel, Field
from datetime import date, datetime
from decimal import Decimal

# Table 4

class PostCropExpenseRequest(BaseModel):

    #financial_year_id : int  - derive from financial year table from expense date
    category_name : str
    description : str
    expense_date : datetime
    total_amount : Decimal
    owner_paid : Decimal
    partner_paid: Decimal
    # owner_percentage: Decimal - derive from category expense table based category name
    # partner_percentage: Decimal - derive from category expense table based category name
    # created_by : str - this derive from who authorised role hitting this endpoint
    # created_at : datetime | None = Field(default = datetime.now)
    # is_deleted : bool | None = Field(default = False)

