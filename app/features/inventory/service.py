from app.extensions import db
from app.features.inventory.model import InventoryMovement
from app.features.inventory.repository import inventory_movement_repository
from app.features.products.repository import product_repository


class InventoryMovementService:
    def list_movements(self, user_id: int) -> list[InventoryMovement]:
        return inventory_movement_repository.list_by_user(user_id)

    def create_manual_movement(self, data, user_id: int) -> InventoryMovement:
        product = product_repository.find_by_id_and_user(data.product_id, user_id)

        if product is None:
            raise ValueError("Producto no encontrado.")

        previous_stock = product.current_stock

        if data.movement_type == "IN":
            new_stock = previous_stock + data.quantity

        elif data.movement_type == "OUT":
            if previous_stock < data.quantity:
                raise ValueError("Stock insuficiente.")
            new_stock = previous_stock - data.quantity

        elif data.movement_type == "ADJUSTMENT":
            new_stock = data.quantity

        else:
            raise ValueError("Tipo de movimiento inválido.")

        movement = InventoryMovement(
            user_id=user_id,
            product_id=product.id,
            created_by=user_id,
            movement_type=data.movement_type,
            source_type="MANUAL",
            source_id=None,
            quantity=data.quantity,
            previous_stock=previous_stock,
            new_stock=new_stock,
            reason=data.reason,
        )

        try:
            product.current_stock = new_stock
            db.session.add(movement)
            db.session.commit()
            return movement

        except Exception:
            db.session.rollback()
            raise

    def serialize_movement(self, movement: InventoryMovement) -> dict:
        return {
            "id": movement.id,
            "user_id": movement.user_id,
            "product_id": movement.product_id,
            "created_by": movement.created_by,
            "movement_type": movement.movement_type,
            "source_type": movement.source_type,
            "source_id": movement.source_id,
            "quantity": movement.quantity,
            "previous_stock": movement.previous_stock,
            "new_stock": movement.new_stock,
            "reason": movement.reason,
            "created_at": movement.created_at.isoformat() if movement.created_at else None,
        }


inventory_movement_service = InventoryMovementService()