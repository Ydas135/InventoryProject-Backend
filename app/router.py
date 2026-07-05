from app.features.auth.route import auth_bp
from app.features.categories.route import categories_bp
from app.features.products.route import products_bp
from app.features.inventory.route import inventory_bp
from app.features.sales.route import sales_bp
from app.features.reports.route import reports_bp
from app.features.dashboard.route import dashboard_bp

def register_routes(app):
    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    app.register_blueprint(categories_bp, url_prefix="/api/v1/categories")
    app.register_blueprint(products_bp, url_prefix="/api/v1/products")
    app.register_blueprint(inventory_bp, url_prefix="/api/v1/inventory")
    app.register_blueprint(sales_bp, url_prefix="/api/v1/sales")
    app.register_blueprint(reports_bp, url_prefix="/api/v1/reports")
    app.register_blueprint(dashboard_bp, url_prefix="/api/v1/dashboard")