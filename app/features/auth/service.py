from flask_jwt_extended import create_access_token

from app.common.security import hash_password, check_password
from app.features.auth.repository import auth_repository
from app.features.users.model import User


class AuthService:
    def register(self, data) -> User:
        existing_user = auth_repository.find_user_by_email(data.email)

        if existing_user is not None:
            raise ValueError("El email ya está registrado.")

        role = auth_repository.find_role_by_name("USER")

        if role is None:
            raise ValueError("Rol USER no existe.")

        user = User(
            name=data.name,
            last_name=data.last_name,
            email=data.email,
            password_hash=hash_password(data.password),
            role_id=role.id,
        )

        return auth_repository.save_user(user)

    def login(self, data) -> dict:
        user = auth_repository.find_user_by_email(data.email)

        if user is None:
            raise ValueError("Credenciales inválidas.")

        if not check_password(data.password, user.password_hash):
            raise ValueError("Credenciales inválidas.")

        if not user.is_active:
            raise ValueError("Usuario inactivo.")

        token = create_access_token(identity=str(user.id))

        return {
            "access_token": token,
            "user": self.serialize_user(user),
        }

    def get_current_user(self, user_id: int) -> User:
        user = auth_repository.find_user_by_id(user_id)

        if user is None or not user.is_active:
            raise ValueError("Usuario no encontrado.")

        return user

    def serialize_user(self, user: User) -> dict:
        return {
            "id": user.id,
            "name": user.name,
            "last_name": user.last_name,
            "email": user.email,
            "role_id": user.role_id,
            "is_active": user.is_active,
        }


auth_service = AuthService()