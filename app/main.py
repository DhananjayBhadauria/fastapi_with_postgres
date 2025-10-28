


from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.routers.v1.home import router as user_router
from app.core.database import init_db

app = FastAPI(title="Async FastAPI + Tortoise ORM")

# serve static files (css/js)
app.mount("/static", StaticFiles(directory="app/static"), name="static")



# setup Jinja2
templates = Jinja2Templates(directory="app/templates")

app.include_router(user_router, prefix="/users", tags=["Users"])

@app.on_event("startup")
async def startup_event():
    print("🚀 Starting FastAPI application...")

# Initialize DB
init_db(app)

