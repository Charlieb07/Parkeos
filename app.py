from flask import Flask, render_template, session, redirect, url_for
from database import init_db, db
from routes.auth import auth

app = Flask(__name__)
app.secret_key = "supersecreto"
init_db(app)

# Registrar rutas
app.register_blueprint(auth)

# Ruta de inicio 
@app.route("/")
def index():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))  # Si no hay sesión, manda al login
    return render_template("index.html", usuario=session.get("usuario_nombre"))

if __name__ == "__main__":
    app.run(debug=True)
