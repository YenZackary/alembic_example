from sqlmodel import SQLModel, Field, Column
from sqlalchemy import String

class User(SQLModel, table=True):
    id: int = Field(primary_key=True)
    name: str = Field(sa_column=Column("name", String, nullable=False))

