from flask import Flask, render_template, session, redirect, url_for
from db_config import db
from flask_migrate import Migrate
  # Solo importa db aquí

def create_app():
    app = Flask(__name__)
    app.secret_key = "supersecreto"

    # Configuración de la base de datos PostgreSQL
    app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://admin:654321@localhost/parkeos"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Inicializa SQLAlchemy con la app
    db.init_app(app)
    migrate = Migrate(app, db)

    # Importa modelos DESPUÉS de inicializar db (para evitar el ciclo)
    with app.app_context():
        from models.registro import Registro
        from models.historial import HistorialAcceso
        from models.parking import EspacioEstacionamiento
        from models.user import Usuario
        from models.vehiculo import Vehiculo 
        from routes.admin import admin_bp

    # Importa Blueprints después de que db y modelos están listos
    from routes.auth import auth
    app.register_blueprint(auth)
    app.register_blueprint(admin_bp)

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
        db.create_all()  # Crea tablas si no existen
    app.run(debug=True)
 