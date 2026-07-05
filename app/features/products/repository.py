from app.extensions import db
from app.features.products.model import Product


class ProductRepository:
    def list_by_user(self, user_id: int) -> list[Product]:
        return Product.query.filter_by(user_id=user_id, is_active=True).order_by(Product.name.asc()).all()

    def find_by_id_and_user(self, product_id: int, user_id: int) -> Product | None:
        return Product.query.filter_by(id=product_id, user_id=user_id, is_active=True).first()

    def find_by_sku_and_user(self, sku: str, user_id: int) -> Product | None:
        return Product.query.filter_by(sku=sku, user_id=user_id, is_active=True).first()

    def save(self, product: Product) -> Product:
        db.session.add(product)
        db.session.commit()
        return product

    def commit(self) -> None:
        db.session.commit()


product_repository = ProductRepository()