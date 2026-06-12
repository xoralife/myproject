from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base


engine = create_engine(
    url="sqlite:///database.db"
    connect_args={"check_same_thread": False}
)


sessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

base = declarative_base()