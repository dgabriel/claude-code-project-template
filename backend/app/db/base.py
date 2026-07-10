from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Declarative base for all ORM models.

    Alembic autogenerate reads Base.metadata (see migrations/env.py); make sure
    every model module is imported there so its tables register.
    """
