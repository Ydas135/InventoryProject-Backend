from decimal import Decimal

from app.extensions import db
from app.features.inventory.model import InventoryMovement
from app.features.products.repository import product_repository
from app.features.sales.model import Sale, SaleItem
from app.features.sales.repository import sale_repository


class SaleService:
    def list_sales(self, user_id: int) -> list[Sale]:
        return sale_repository.list_by_user(user_id)

    def get_sale(self, sale_id: int, user_id: int) -> Sale:
        sale = sale_repository.find_by_id_and_user(sale_id, user_id)

        if sale is None:
            raise ValueError("Venta no encontrada.")

        return sale

    def create_sale(self, data, user_id: int) -> Sale:
        products_by_id = {}
        total_amount = Decimal("0.00")

        for item in data.items:
            if item.product_id in products_by_id:
                raise ValueError("No repitas el mismo producto en una venta.")

            product = product_repository.find_by_id_and_user(item.product_id, user_id)

            if product is None:
                raise ValueError(f"Producto {item.product_id} no encontrado.")

            if product.current_stock < item.quantity:
                raise ValueError(f"Stock insuficiente para el producto {product.name}.")

            products_by_id[item.product_id] = product
            total_amount += product.sale_price * item.quantity

        sale = Sale(
            user_id=user_id,
            total_amount=total_amount,
            status="COMPLETED"
        )

        try:
            db.session.add(sale)
            db.session.flush()

            for item in data.items:
                product = products_by_id[item.product_id]
                previous_stock = product.current_stock
                new_stock = previous_stock - item.quantity
                subtotal = product.sale_price * item.quantity

                sale_item = SaleItem(
                    sale_id=sale.id,
                    product_id=product.id,
                    quantity=item.quantity,
                    unit_price=product.sale_price,
                    subtotal=subtotal
                )

                movement = InventoryMovement(
                    user_id=user_id,
                    product_id=product.id,
                    created_by=user_id,
                    movement_type="OUT",
                    source_type="SALE",
                    source_id=sale.id,
                    quantity=item.quantity,
                    previous_stock=previous_stock,
                    new_stock=new_stock,
                    reason=f"Venta registrada #{sale.id}"
                )

                product.current_stock = new_stock

                db.session.add(sale_item)
                db.session.add(movement)

            db.session.commit()
            return sale

        except Exception:
            db.session.rollback()
            raise

    def serialize_sale(self, sale: Sale) -> dict:
        return {
            "id": sale.id,
            "user_id": sale.user_id,
            "total_amount": str(sale.total_amount),
            "status": sale.status,
            "created_at": sale.created_at.isoformat() if sale.created_at else None,
            "items": [
                {
                    "id": item.id,
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "unit_price": str(item.unit_price),
                    "subtotal": str(item.subtotal),
                }
                for item in sale.items
            ],
        }


sale_service = SaleService()