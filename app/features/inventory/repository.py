from app.extensions import db
from app.features.inventory.model import InventoryMovement


class InventoryMovementRepository:
    def list_by_user(self, user_id: int) -> list[InventoryMovement]:
        return (
            InventoryMovement.query
            .filter_by(user_id=user_id)
            .order_by(InventoryMovement.created_at.desc())
            .all()
        )

    def save(self, movement: InventoryMovement) -> InventoryMovement:
        db.session.add(movement)
        db.session.commit()
        return movement

    def commit(self) -> None:
        db.session.commit()

    def rollback(self) -> None:
        db.session.rollback()


inventory_movement_repository = InventoryMovementRepository()