from pydantic import BaseModel, Field

# Table 7
class PostPartnerTransactionRequest(BaseModel):

    
    financial_year_id : int
    transaction_date : str | None = Field(default = datetime.now())
    transaction_type : str #transaction_type	String	expense_adjustment
    amount : decimal
    description : str
    created_by : str

