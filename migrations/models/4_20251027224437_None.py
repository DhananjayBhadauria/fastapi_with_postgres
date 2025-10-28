from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "user" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "name" VARCHAR(100) NOT NULL,
    "email" VARCHAR(255) NOT NULL UNIQUE,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "is_active" BOOL NOT NULL DEFAULT True
);
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSONB NOT NULL
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztlm1v2jAQx78KyqtO6qqW0QftXcKYylRgasM2taoik5hg4dg0dtqiiu9en5PgJEBUpq"
    "IVaa8g/7uL737n2PdiRTzAVBwNBY6tr40Xi6EIqz8l/bBhodnMqCBINKLaMck9RkLGyJdK"
    "GyMqsJICLPyYzCThTKksoRRE7itHwkIjJYw8JNiTPMRyovO4u1cyYQF+xiJ/nE29McE0KK"
    "VJAlhb656cz7TWZfK7doTVRp7PaRIx4zybywlnS2/CJKghZjhGEsPrZZxA+pBdVmVeUZqp"
    "cUlTLMQEeIwSKgvlvpGBzxnwU9kIXWAIq3xunrTOWxdfzloXykVnslTOF2l5pvY0UBPou9"
    "ZC25FEqYfGaLjp3xVy7QmK16PL/SvwVMpVeDmqOnq5YPCZLfNO/CL07FHMQjlRjyfHxzW0"
    "ftnX7Uv7+kB5fYJquNrG6d7uZ6ZmagOkBiGOEKHbMFwGvA/EnW/BEsLm6ekbECqvjQi1rY"
    "zQjzEU7CG5yvGbskgS4fUsy5EVoEEWepT/+aB7VNUQDBidZ72r4et2e50b1+79hEoiIR6o"
    "RmS7HbA0tTqvqAdnlVYsX9L43XUvG/DYuB30O5ogFzKM9YrGz721ICeUSO4x/uShoLDNcj"
    "UHU2osEZ66CsjjmjPG4ZxixDac0MW4SldHKnBXjVx+On/VyJrGOYPBValnTtetfCDDntNR"
    "h49ulnIiEpsjHO698bRwgoMwQv70CcWBt2LhTb7Jd9UUNaOqghgKNSGoE6rKpgAbx8SfrJ"
    "sPMkvthICMz/8ZYY9mhEccC0hpiyuuELKfk8JOrjn4NLaAmLnvJ8CdjFpqRYnZmiHhx82g"
    "v2FAMCEVkEOmCrwLiC8PG5QIef8xsdZQhKpLl0oO76Bn/6lybV8NnOoNDy9w/vX1sngFxD"
    "+b+w=="
)
