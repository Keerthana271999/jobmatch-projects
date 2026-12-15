from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = ""

# connect database
engine = create_engine(db_url)

# creates sessison - session in simple: anything you connect it is a session (you connect to server, DB, a service...)
session = sessionmaker(autoflush=False, autocommit=False, bind=engine)

# gives session to API's for communication


def get_db():
    with session() as db:
        yield db
