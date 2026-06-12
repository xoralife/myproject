from app.database import Base
from sqlalchemy.orm import mapped , mappedcolumn

class User(Base):
    id : mapped[int ] = mapped_coloumn(
        primary_key=True
    )
    name : mapped[str]
    age : mapped[int]