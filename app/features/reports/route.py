from flask import Blueprint
from flask_jwt_extended import get_jwt_identity, jwt_required

from app.features.products.service import product_service
from app.features.reports.service import report_service

reports_bp = Blueprint("reports", __name__)


@reports_bp.get("/low-stock")
@jwt_required()
def low_stock():
    user_id = int(get_jwt_identity())
    products = report_service.get_low_stock_products(user_id)

    return {
        "products": [
            product_service.serialize_product(product)
            for product in products
        ]
    }, 200


@reports_bp.get("/sales-summary")
@jwt_required()
def sales_summary():
    user_id = int(get_jwt_identity())
    summary = report_service.get_sales_summary(user_id)

    return {"summary": summary}, 200