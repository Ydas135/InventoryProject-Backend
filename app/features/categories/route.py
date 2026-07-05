from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from pydantic import ValidationError

from app.features.categories.schema import CategoryCreateSchema, CategoryUpdateSchema
from app.features.categories.service import category_service

categories_bp = Blueprint("categories", __name__)


@categories_bp.get("")
@jwt_required()
def list_categories():
    user_id = int(get_jwt_identity())
    categories = category_service.list_categories(user_id)

    return {
        "categories": [
            category_service.serialize_category(category)
            for category in categories
        ]
    }, 200


@categories_bp.post("")
@jwt_required()
def create_category():
    try:
        user_id = int(get_jwt_identity())
        data = CategoryCreateSchema.model_validate(request.get_json())

        category = category_service.create_category(data, user_id)

        return {
            "message": "Categoría creada correctamente.",
            "category": category_service.serialize_category(category)
        }, 201

    except ValidationError as error:
        return {"error": error.errors()}, 400

    except ValueError as error:
        return {"error": str(error)}, 400


@categories_bp.get("/<int:category_id>")
@jwt_required()
def get_category(category_id: int):
    try:
        user_id = int(get_jwt_identity())
        category = category_service.get_category(category_id, user_id)

        return {
            "category": category_service.serialize_category(category)
        }, 200

    except ValueError as error:
        return {"error": str(error)}, 404


@categories_bp.put("/<int:category_id>")
@jwt_required()
def update_category(category_id: int):
    try:
        user_id = int(get_jwt_identity())
        data = CategoryUpdateSchema.model_validate(request.get_json())

        category = category_service.update_category(category_id, data, user_id)

        return {
            "message": "Categoría actualizada correctamente.",
            "category": category_service.serialize_category(category)
        }, 200

    except ValidationError as error:
        return {"error": error.errors()}, 400

    except ValueError as error:
        return {"error": str(error)}, 400


@categories_bp.delete("/<int:category_id>")
@jwt_required()
def delete_category(category_id: int):
    try:
        user_id = int(get_jwt_identity())
        category_service.delete_category(category_id, user_id)

        return {"message": "Categoría eliminada correctamente."}, 200

    except ValueError as error:
        return {"error": str(error)}, 404