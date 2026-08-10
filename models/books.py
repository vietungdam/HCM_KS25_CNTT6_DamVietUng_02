from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class DishModel(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(100), unique=True, nullable=False)
    price = Column(Float, nullable=False)
    genre_id = Column(Integer, ForeignKey("categories.id"), nullable=False)

    genre_id = relationship("GenresModel", back_populates="books")
    
