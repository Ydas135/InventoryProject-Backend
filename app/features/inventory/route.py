from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from pydantic import ValidationError

from app.features.inventory.schema import InventoryMovementCreateSchema
from app.features.inventory.service import inventory_movement_service

inventory_bp = Blueprint("inventory", __name__)


@inventory_bp.get("/movements")
@jwt_required()
def list_movements():
    user_id = int(get_jwt_identity())
    movements = inventory_movement_service.list_movements(user_id)

    return {
        "movements": [
            inventory_movement_service.serialize_movement(movement)
            for movement in movements
        ]
    }, 200


@inventory_bp.post("/movements")
@jwt_required()
def create_movement():
    try:
        user_id = int(get_jwt_identity())
        data = InventoryMovementCreateSchema.model_validate(request.get_json())

        movement = inventory_movement_service.create_manual_movement(data, user_id)

        return {
            "message": "Movimiento de inventario registrado correctamente.",
            "movement": inventory_movement_service.serialize_movement(movement),
        }, 201

    except ValidationError as error:
        return {"error": error.errors()}, 400

    except ValueError as error:
        return {"error": str(error)}, 400