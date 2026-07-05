from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from pydantic import ValidationError

from app.features.products.schema import ProductCreateSchema, ProductUpdateSchema
from app.features.products.service import product_service

products_bp = Blueprint("products", __name__)


@products_bp.get("")
@jwt_required()
def list_products():
    user_id = int(get_jwt_identity())
    products = product_service.list_products(user_id)

    return {
        "products": [
            product_service.serialize_product(product)
            for product in products
        ]
    }, 200


@products_bp.post("")
@jwt_required()
def create_product():
    try:
        user_id = int(get_jwt_identity())
        data = ProductCreateSchema.model_validate(request.get_json())

        product = product_service.create_product(data, user_id)

        return {
            "message": "Producto creado correctamente.",
            "product": product_service.serialize_product(product),
        }, 201

    except ValidationError as error:
        return {"error": error.errors()}, 400

    except ValueError as error:
        return {"error": str(error)}, 400


@products_bp.get("/<int:product_id>")
@jwt_required()
def get_product(product_id: int):
    try:
        user_id = int(get_jwt_identity())
        product = product_service.get_product(product_id, user_id)

        return {"product": product_service.serialize_product(product)}, 200

    except ValueError as error:
        return {"error": str(error)}, 404


@products_bp.put("/<int:product_id>")
@jwt_required()
def update_product(product_id: int):
    try:
        user_id = int(get_jwt_identity())
        data = ProductUpdateSchema.model_validate(request.get_json())

        product = product_service.update_product(product_id, data, user_id)

        return {
            "message": "Producto actualizado correctamente.",
            "product": product_service.serialize_product(product),
        }, 200

    except ValidationError as error:
        return {"error": error.errors()}, 400

    except ValueError as error:
        return {"error": str(error)}, 400


@products_bp.delete("/<int:product_id>")
@jwt_required()
def delete_product(product_id: int):
    try:
        user_id = int(get_jwt_identity())
        product_service.delete_product(product_id, user_id)

        return {"message": "Producto eliminado correctamente."}, 200

    except ValueError as error:
        return {"error": str(error)}, 404
    
@products_bp.post("/<int:product_id>/image")
@jwt_required()
def upload_product_image(product_id: int):
    try:
        user_id = int(get_jwt_identity())

        if "image" not in request.files:
            return {"error": "La imagen es requerida."}, 400

        image_file = request.files["image"]

        product = product_service.upload_product_image(
            product_id=product_id,
            image_file=image_file,
            user_id=user_id
        )

        return {
            "message": "Imagen subida correctamente.",
            "product": product_service.serialize_product(product),
        }, 200

    except ValueError as error:
        return {"error": str(error)}, 400