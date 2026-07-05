from app.features.categories.model import Category
from app.features.categories.repository import category_repository


class CategoryService:
    def list_categories(self, user_id: int) -> list[Category]:
        return category_repository.list_by_user(user_id)

    def get_category(self, category_id: int, user_id: int) -> Category:
        category = category_repository.find_by_id_and_user(category_id, user_id)

        if category is None:
            raise ValueError("Categoría no encontrada.")

        return category

    def create_category(self, data, user_id: int) -> Category:
        existing_category = category_repository.find_by_name_and_user(data.name, user_id)

        if existing_category is not None:
            raise ValueError("Ya existe una categoría con ese nombre.")

        category = Category(
            name=data.name,
            description=data.description,
            user_id=user_id
        )

        return category_repository.save(category)

    def update_category(self, category_id: int, data, user_id: int) -> Category:
        category = self.get_category(category_id, user_id)

        existing_category = category_repository.find_by_name_and_user(data.name, user_id)

        if existing_category is not None and existing_category.id != category.id:
            raise ValueError("Ya existe una categoría con ese nombre.")

        category.name = data.name
        category.description = data.description

        category_repository.commit()

        return category

    def delete_category(self, category_id: int, user_id: int) -> None:
        category = self.get_category(category_id, user_id)
        category_repository.delete(category)

    def serialize_category(self, category: Category) -> dict:
        return {
            "id": category.id,
            "user_id": category.user_id,
            "name": category.name,
            "description": category.description,
            "created_at": category.created_at.isoformat() if category.created_at else None,
            "updated_at": category.updated_at.isoformat() if category.updated_at else None,
        }


category_service = CategoryService()