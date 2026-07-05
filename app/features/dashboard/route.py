from flask import Blueprint
from flask_jwt_extended import get_jwt_identity, jwt_required

from app.features.dashboard.service import dashboard_service

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.get("/stats")
@jwt_required()
def stats():
    user_id = int(get_jwt_identity())
    data = dashboard_service.get_stats(user_id)

    return {"stats": data}, 200