from sqlalchemy import func

from app.extensions import db
from app.features.categories.model import Category
from app.features.products.model import Product
from app.features.sales.model import Sale


class DashboardService:
    def get_stats(self, user_id: int) -> dict:
        total_products = (
            db.session.query(func.count(Product.id))
            .filter(Product.user_id == user_id, Product.is_active == True)
            .scalar()
        )

        total_categories = (
            db.session.query(func.count(Category.id))
            .filter(Category.user_id == user_id)
            .scalar()
        )

        total_sales = (
            db.session.query(func.count(Sale.id))
            .filter(Sale.user_id == user_id)
            .scalar()
        )

        total_revenue = (
            db.session.query(func.coalesce(func.sum(Sale.total_amount), 0))
            .filter(Sale.user_id == user_id)
            .scalar()
        )

        return {
            "total_products": total_products,
            "total_categories": total_categories,
            "total_sales": total_sales,
            "total_revenue": str(total_revenue),
        }


dashboard_service = DashboardService()