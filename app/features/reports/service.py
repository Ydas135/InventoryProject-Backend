from sqlalchemy import func

from app.extensions import db
from app.features.products.model import Product
from app.features.sales.model import Sale


class ReportService:
    def get_low_stock_products(self, user_id: int) -> list[Product]:
        return (
            Product.query
            .filter(
                Product.user_id == user_id,
                Product.is_active == True,
                Product.current_stock <= Product.min_stock
            )
            .order_by(Product.current_stock.asc())
            .all()
        )

    def get_sales_summary(self, user_id: int) -> dict:
        result = (
            db.session.query(
                func.count(Sale.id),
                func.coalesce(func.sum(Sale.total_amount), 0)
            )
            .filter(Sale.user_id == user_id)
            .first()
        )

        total_sales = result[0]
        total_revenue = result[1]

        return {
            "total_sales": total_sales,
            "total_revenue": str(total_revenue)
        }


report_service = ReportService()