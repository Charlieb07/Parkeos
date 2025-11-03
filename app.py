from flask import Flask, render_template, session, redirect, url_for, request
from db_config import db
from flask_migrate import Migrate

def create_app():
    app = Flask(__name__)
    app.secret_key = "supersecreto"

    # Configuración de la base de datos PostgreSQL
    app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://admin:654321@localhost/parkeos"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Inicializa SQLAlchemy con la app
    db.init_app(app)
    migrate = Migrate(app, db)

    # Importa modelos (aseguramos que estén cargados)
    with app.app_context():
        from models.registro import Registro
        from models.historial import HistorialAcceso
        from models.parking import EspacioEstacionamiento
        from models.user import Usuario
        from models.vehiculo import Vehiculo 

    # Importa Blueprints (fuera del app_context)
    from routes.auth import auth
    from routes.admin import admin_bp

    # Registro de Blueprints con prefijos opcionales
    app.register_blueprint(auth, url_prefix="/")
    app.register_blueprint(admin_bp, url_prefix="/admin")

    # Ruta principal
    @app.route("/inicio_de_sesion")
    def index():
        if "usuario_id" not in session:
            return redirect(url_for("auth.login"))
        return render_template("index.html", usuario=session.get("usuario_nombre"))

    # Middleware: evita acceso a páginas protegidas con botón "Atrás"
    @app.after_request
    def add_header(response):
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, post-check=0, pre-check=0, max-age=0"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
        return response

    return app


# Punto de entrada
if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()  # Crea tablas si no existen
    app.run(debug=True)
