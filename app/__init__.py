from flask import Flask

from app.config import Config
from app.extensions import db, migrate, jwt, cors, swagger


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app)
    swagger.init_app(app)

    from app.features.roles.model import Role
    from app.features.users.model import User
    from app.features.categories.model import Category
    from app.features.products.model import Product
    from app.features.inventory.model import InventoryMovement
    from app.features.sales.model import Sale, SaleItem

    from app.router import register_routes
    register_routes(app)

    return app