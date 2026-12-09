from pydantic import BaseModel, Field
from decimal import Decimal

# this admin can only edit these, whenever new expense comes

# Table 3
class PostExpenseCategoryRequest(BaseModel):
    
    
    category_name : str
    expense_type : str
    owner_percentage : Decimal
    partner_percentage : Decimal
    is_active : bool | None = Field(default = True)
    """
    category_name	String	Fertilizer
    expense_type	String	crop / land_development"""

