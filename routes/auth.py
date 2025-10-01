from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import db
from models.user import Usuario

auth = Blueprint("auth", __name__)

# Registro
@auth.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        nombre = request.form["nombre"]
        correo = request.form["correo"]
        contrasenia = request.form["contrasenia"]
        telefono = request.form.get("telefono", "")
        rol = request.form.get("rol", "alumno")

        nuevo_usuario = Usuario(
            nombre=nombre,
            correo=correo,
            contrasenia=contrasenia,  
            telefono=telefono,
            rol=rol
        )
        db.session.add(nuevo_usuario)
        db.session.commit()
        flash("Usuario registrado correctamente", "success")
        return redirect(url_for("auth.login"))

    return render_template("registro.html")

# Login
@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        correo = request.form["correo"]
        contrasenia = request.form["contrasenia"]

        user = Usuario.query.filter_by(correo=correo, contrasenia=contrasenia).first()

        if user:
            session["usuario_id"] = user.id_usuario
            session["usuario_nombre"] = user.nombre
            session["usuario_rol"] = user.rol
            flash(f"Bienvenido {user.nombre}", "success")
            return redirect(url_for("index"))
        else:
            flash("Correo o contraseña incorrectos", "danger")

    return render_template("inicio_de_sesion.html")

# Logout
@auth.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada correctamente", "info")
    return redirect(url_for("auth.login"))
