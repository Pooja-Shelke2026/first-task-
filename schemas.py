from pydantic import BaseModel

class StudentBase(BaseModel):
    name: str
    year: int

class StudentCreate(StudentBase):
    pass

class StudentUpdate(StudentBase):
    pass

class StudentOut(StudentBase):
    id: int
    class Config:
        orm_mode = True
