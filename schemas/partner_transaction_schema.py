from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import date, datetime
# Table 7
class PostPartnerTransactionRequest(BaseModel):

    
    # financial_year_id : int - derive from transaction date 
    transaction_date : datetime | None = Field(default = datetime.now)
    transaction_type : str #transaction_type	String	expense_adjustment
    amount : Decimal
    description : str
    created_by : str  # but in future derive from autheticated role

