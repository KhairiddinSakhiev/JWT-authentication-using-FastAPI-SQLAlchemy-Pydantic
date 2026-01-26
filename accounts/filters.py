from pydantic import BaseModel, Field
from typing import Optional, Literal


class UserFilter(BaseModel):
    username:Optional[str]=None
    search:Optional[str]=None
    
    limit:int = Field(default=5, ge=1, le=50)
    offset:int = Field(default=0, ge=0)