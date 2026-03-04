from pydantic import BaseModel, EmailStr, Field, ValidationError



class User(BaseModel):
    id: int
    name: str = Field(min_length=3, max_length=50)
    email: EmailStr
    

user = User(
    id=1,
    name="mariem",
    email="mariem@email.com",
    age=21
)

print(user)
