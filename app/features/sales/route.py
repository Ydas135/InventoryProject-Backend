from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from pydantic import ValidationError

from app.features.sales.schema import SaleCreateSchema
from app.features.sales.service import sale_service

sales_bp = Blueprint("sales", __name__)


@sales_bp.get("")
@jwt_required()
def list_sales():
    user_id = int(get_jwt_identity())
    sales = sale_service.list_sales(user_id)

    return {
        "sales": [
            sale_service.serialize_sale(sale)
            for sale in sales
        ]
    }, 200


@sales_bp.post("")
@jwt_required()
def create_sale():
    try:
        user_id = int(get_jwt_identity())
        data = SaleCreateSchema.model_validate(request.get_json())

        sale = sale_service.create_sale(data, user_id)

        return {
            "message": "Venta registrada correctamente.",
            "sale": sale_service.serialize_sale(sale),
        }, 201

    except ValidationError as error:
        return {"error": error.errors()}, 400

    except ValueError as error:
        return {"error": str(error)}, 400


@sales_bp.get("/<int:sale_id>")
@jwt_required()
def get_sale(sale_id: int):
    try:
        user_id = int(get_jwt_identity())
        sale = sale_service.get_sale(sale_id, user_id)

        return {"sale": sale_service.serialize_sale(sale)}, 200

    except ValueError as error:
        return {"error": str(error)}, 404