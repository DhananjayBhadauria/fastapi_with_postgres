from tortoise.contrib.fastapi import register_tortoise
from app.core.config import DATABASE_URL


def init_db(app):
    register_tortoise(
        app,
        db_url=DATABASE_URL,
        modules={"models": ["app.models.user"]},  # list of all model modules
        generate_schemas=False,  # we’ll use migrations instead
        add_exception_handlers=True,
    )


TORTOISE_ORM = {
    "connections": {"default": DATABASE_URL},
    "apps": {
        "models": {
            "models": ["app.models.user", "aerich.models"],
            "default_connection": "default",
        },
    },
}
