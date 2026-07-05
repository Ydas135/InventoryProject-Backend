from app import create_app
from app.extensions import db
from app.features.roles.model import Role

app = create_app()

roles = ["ADMIN", "USER"]


with app.app_context():
    for role_name in roles:
        exists = Role.query.filter_by(name=role_name).first()

        if not exists:
            db.session.add(Role(name=role_name))

    db.session.commit()
    print("Roles creados correctamente.")