from pydantic import BaseModel, Field
from datetime import date, datetime


class PostAuditRequest(BaseModel):
    
    table_name : str
    record_id : int
    old_value : str # json
    new_value : str # json
    modified_by : str
    modified_at : datetime | None = Field(default = datetime.now)