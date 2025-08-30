from pydantic import BaseModel, Field
from typing import Optional

class TodoCreate(BaseModel):
    title:str = Field(min_length=1,max_length=30)
    description:str = Field(min_length=3,max_length=300)


class TodoSchema(TodoCreate):
    id:int


class TodoUpdate(BaseModel):
    title:Optional[str] = None
    description:Optional[str] = None


    