# from sqlalchemy import Integer, String, ForeignKey, UniqueConstraint
# from sqlalchemy.orm import mapped_column, Mapped, relationship
#
# from models.base import Model
#
#
# class Film(Model):
#     title: Mapped[str] = mapped_column(String(255))
#     description: Mapped[str] = mapped_column(String, nullable=True)
#     release_year: Mapped[int] = mapped_column(Integer, nullable=True)
#
#     categories: Mapped[list['Category']] = relationship('Category', secondary='film_categories', back_populates='films')
#
#     def __str__(self):
#         return f"{self.id}, {self.title}"
#
#     def __repr__(self):
#         return self.title
#
#
# class Category(Model):
#     name: Mapped[str] = mapped_column(String(25))
#
#     films: Mapped[list['Film']] = relationship('Film', secondary='film_categories', back_populates='categories')
#
#
# class FilmCategory(Model):
#     film_id: Mapped[int] = mapped_column(ForeignKey('films.id'))
#     category_id: Mapped[int] = mapped_column(ForeignKey('categories.id'))
#
#     __table_args__ = (UniqueConstraint('film_id', 'category_id'),)
