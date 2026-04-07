from sqlalchemy import Column, Integer, String
from database import Base

class post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, index=True)
    post_url= Column(String, index=True)
    date_created = Column(String, index=True)