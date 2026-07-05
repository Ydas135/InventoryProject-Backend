from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from pydantic import ValidationError

from app.features.auth.schema import RegisterSchema, LoginSchema
from app.features.auth.service import auth_service

auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/register")
def register():
    try:
        data = RegisterSchema.model_validate(request.get_json())
        user = auth_service.register(data)

        return {
            "message": "Usuario registrado correctamente.",
            "user": auth_service.serialize_user(user),
        }, 201

    except ValidationError as error:
        return {"error": error.errors()}, 400

    except ValueError as error:
        return {"error": str(error)}, 400


@auth_bp.post("/login")
def login():
    try:
        data = LoginSchema.model_validate(request.get_json())
        result = auth_service.login(data)

        return result, 200

    except ValidationError as error:
        return {"error": error.errors()}, 400

    except ValueError as error:
        return {"error": str(error)}, 401


@auth_bp.get("/me")
@jwt_required()
def me():
    try:
        user_id = int(get_jwt_identity())
        user = auth_service.get_current_user(user_id)

        return {
            "user": auth_service.serialize_user(user)
        }, 200

    except ValueError as error:
        return {"error": str(error)}, 404