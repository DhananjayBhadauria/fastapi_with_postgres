# schemas/user.py
from pydantic import BaseModel, EmailStr
from tortoise.contrib.pydantic import pydantic_model_creator
from app.models.user import User

class UserCreate(BaseModel):        # custom input model
    name: str
    email: EmailStr

UserOut = pydantic_model_creator(User, name="UserOut")   # tortoise output model
