from sqlalchemy import Column, Integer, String, Boolean
from app.core.db.base import Base

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)

    phone = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)


    
