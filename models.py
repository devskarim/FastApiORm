from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base 

class Category(Base): 
	__tablename__ = "Category"

	id: Mapped[str] = mapped_column(primary_key=True)
	name: Mapped[str] = mapped_column(String(100))

	product: Mapped[list["Product"]] = relationship(back_populates="category", cascade="all, delete") 

	def __str__(self):
		return f"name = {self.name}"
	

class Product(Base): 
	__tablename__ = "Product" 

	id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
	name: Mapped[int] = mapped_column(String(200))
	category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))

	category: Mapped["Category"] = relationship(back_populates="product")

	def __str__(self):
		return self.name