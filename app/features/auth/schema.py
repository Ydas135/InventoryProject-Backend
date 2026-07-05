from pydantic import BaseModel, EmailStr, Field

class RegisterSchema(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    last_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)
    
class LoginSchema(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)
    
    