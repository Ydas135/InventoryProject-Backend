from app.extensions import db
from app.features.users.model import User
from app.features.roles.model import Role


class AuthRepository:
    def find_user_by_email(self, email: str) -> User | None:
        return User.query.filter_by(email=email).first()

    def find_user_by_id(self, user_id: int) -> User | None:
        return db.session.get(User, user_id)

    def find_role_by_name(self, name: str) -> Role | None:
        return Role.query.filter_by(name=name).first()

    def save_user(self, user: User) -> User:
        db.session.add(user)
        db.session.commit()
        return user


auth_repository = AuthRepository()