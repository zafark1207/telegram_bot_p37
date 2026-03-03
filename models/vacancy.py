from sqlalchemy import String, Integer
from sqlalchemy.orm import mapped_column, Mapped
from models.base import Model

from models.base import CreatedBaseModel


# class Region(CreatedBaseModel):
#     name: Mapped[int] = mapped_column(String(255))
#
#     def __str__(self):
#         return f"{self.name}"
#
#     def __repr__(self):
#         return f"{self.name}"
#
#
# class District(CreatedBaseModel):
#     name: Mapped[str] = mapped_column(String(255))
#     region: Mapped[int] = mapped_column(Integer, nullable=True)
#
#     def __str__(self):
#         return f"{self.name}"
#
#     def __repr__(self):
#         return f"{self.name}"


class Category(Model):
    name: Mapped[str] = mapped_column(String(255))
    def __str__(self):
        return f"{self.name}"

class Vacancy(Model):
    name: Mapped[str] = mapped_column(String(255))
    salary: Mapped[int] = mapped_column(Integer)
    category_id: Mapped[int] = mapped_column(Integer)

    def __str__(self):
        return f"{self.name}"
