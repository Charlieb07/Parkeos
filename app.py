from flask import Flask, render_template, session, redirect, url_for
from flask_migrate import Migrate
from db_config import db
from dotenv import load_dotenv
import os

# Cargar variables de entorno
load_dotenv()

def create_app():
    app = Flask(__name__)
    app.secret_key = os.getenv("SECRET_KEY", "default_secret")

    # Configuración de la base de datos desde .env
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Inicializa la base de datos y las migraciones
    db.init_app(app)
    Migrate(app, db)

    # Importa modelos dentro del contexto
    with app.app_context():
        from models.registro import Registro
        from models.historial import HistorialAcceso
        from models.parking import EspacioEstacionamiento
        from models.user import Usuario
        from models.vehiculo import Vehiculo

    # Importa y registra blueprints
    from routes.auth import auth
    app.register_blueprint(auth)

    # Rutas simples
    @app.route("/inicio_de_sesion")
    def index():
        if "usuario_id" not in session:
            return redirect(url_for("auth.login"))
        return render_template("index.html", usuario=session.get("usuario_nombre"))

    return app

# Punto de entrada
if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()  # Crea tablas si no existen (solo para desarrollo)
    app.run(debug=True)
