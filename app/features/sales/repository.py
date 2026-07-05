from app.extensions import db
from app.features.sales.model import Sale


class SaleRepository:
    def list_by_user(self, user_id: int) -> list[Sale]:
        return (
            Sale.query
            .filter_by(user_id=user_id)
            .order_by(Sale.created_at.desc())
            .all()
        )

    def find_by_id_and_user(self, sale_id: int, user_id: int) -> Sale | None:
        return Sale.query.filter_by(id=sale_id, user_id=user_id).first()

    def add(self, sale: Sale) -> Sale:
        db.session.add(sale)
        return sale


sale_repository = SaleRepository()