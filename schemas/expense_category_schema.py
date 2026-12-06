from pydantic import BaseModel, Field

# this admin can only edit these, whenever new expense comes

# Table 3
class PostExpenseCategoryRequest(BaseModel):
    
    
    category_name : str
    expense_type : str
    owner_percentage : decimal
    partner_percentage : decimal
    is_active : bool | None
    """
    category_name	String	Fertilizer
    expense_type	String	crop / land_development"""

