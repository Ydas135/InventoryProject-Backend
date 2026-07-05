from app.features.auth.route import auth_bp
from app.features.categories.route import categories_bp
from app.features.products.route import products_bp

def register_routes(app):
    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    app.register_blueprint(categories_bp, url_prefix="/api/v1/categories")
    app.register_blueprint(products_bp, url_prefix="/api/v1/products")