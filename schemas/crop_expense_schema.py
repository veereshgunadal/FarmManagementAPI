from pydantic import BaseModel, Field

# Table 4

class PostCropExpenseRequest(BaseModel):

    financial_year_id : int
    category_id : int
    description : str
    expense_date : str | None = Field(default = datetime.now())
    total_amount : decimal
    owner_paid : decimal
    partner_paid: decimal
    owner_percentage: decimal
    partner_percentage: decimal
    created_by : str
    created_at : str | None = Field(default = datetime.now())
    is_deleted : bool | None

