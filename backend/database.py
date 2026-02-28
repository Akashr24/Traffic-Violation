from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///traffic.db")
Base = declarative_base()

class Violation(Base):
    __tablename__ = "violations"

    id = Column(Integer, primary_key=True)
    plate = Column(String)
    type = Column(String)
    fine = Column(String)

Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
