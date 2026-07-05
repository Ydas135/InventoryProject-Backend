from app.extensions import db
from app.features.categories.model import Category


class CategoryRepository:
    def list_by_user(self, user_id: int) -> list[Category]:
        return Category.query.filter_by(user_id=user_id).order_by(Category.name.asc()).all()

    def find_by_id_and_user(self, category_id: int, user_id: int) -> Category | None:
        return Category.query.filter_by(id=category_id, user_id=user_id).first()

    def find_by_name_and_user(self, name: str, user_id: int) -> Category | None:
        return Category.query.filter_by(name=name, user_id=user_id).first()

    def save(self, category: Category) -> Category:
        db.session.add(category)
        db.session.commit()
        return category

    def delete(self, category: Category) -> None:
        db.session.delete(category)
        db.session.commit()

    def commit(self) -> None:
        db.session.commit()


category_repository = CategoryRepository()