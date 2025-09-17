from datetime import datetime
from pydantic import BaseModel

class BaseSchema(BaseModel):
    model_config = {"from_attributes": True}  # replaces orm_mode in Pydantic v2

class CommonFieldsSchema(BaseSchema):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
