from .. import create_app
from ..extensions import db

app = create_app()

with app.app_context():
    try:
        db.session.execute(db.text("SELECT 1"))
        print("Conexión correcta a PostgreSQL.")
    except Exception as error:
        print("Error de conexión:")
        print(error)