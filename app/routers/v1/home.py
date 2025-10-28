from fastapi.templating import Jinja2Templates
from .__init__ import router

from fastapi import HTTPException
from app.models.user import User
from app.schemas.user import UserCreate, UserOut
from app.main import Request

templates = Jinja2Templates(directory="app/templates")


@router.post("/", response_model=UserOut)
async def create_user(user: UserCreate):
    existing = await User.filter(email=user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists.")
    obj = await User.create(**user.dict())
    return await UserOut.from_tortoise_orm(obj)


@router.get(
    "/",
)
async def list_users(request: Request):
    # return await UserOut.from_queryset(User.all())
    users = await User.all()
    return templates.TemplateResponse(
        "home/home.html", {"request": request, "users": users, "title": "Users"}
    )
