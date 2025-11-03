from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError
from db_config import db
from models.user import Usuario
from models.vehiculo import Vehiculo
from functools import wraps
import qrcode
import io

auth = Blueprint("auth", __name__)

# ----------------- DECORADORES DE SEGURIDAD -----------------
def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'usuario_id' not in session:
            flash("Por favor, inicia sesión para continuar.", "warning")
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return wrapper

def rol_requerido(*roles):
    """Permite el acceso solo a ciertos roles (ejemplo: @rol_requerido('alumno', 'profesor'))"""
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if 'usuario_rol' not in session:
                flash("Por favor, inicia sesión para continuar.", "warning")
                return redirect(url_for('auth.login'))
            if session.get('usuario_rol') not in roles:
                flash("No tienes permiso para acceder a esta página.", "danger")
                return redirect(url_for('auth.login'))
            return f(*args, **kwargs)
        return wrapper
    return decorator

# ----------------- SELECCIÓN DE ROL -----------------
@auth.route("/crear_cuenta", methods=["GET"])
def crear_cuenta():
    return render_template("crear_cuenta.html")

@auth.route("/select_role", methods=["POST"])
def select_role():
    rol = request.form["rol"]
    session["registro_rol"] = rol  # Guardamos el rol en sesión

    if rol == "alumno":
        return render_template("crear_estudiante.html")
    elif rol == "profesor":
        return render_template("crear_profesor.html")
    elif rol == "visitante":
        return render_template("crear_visitante.html")
    else:
        flash("Rol no válido.", "danger")
        return redirect(url_for("auth.crear_cuenta"))

# ----------------- ESTUDIANTE -----------------
@auth.route("/crearestudiante", methods=["GET", "POST"])
def crear_estudiante():
    if request.method == "POST":
        nombre = request.form["nombre"]
        apellido = request.form["apellido"]
        email = request.form["email"]
        matricula = int(request.form["matricula"])
        password = request.form["password"]

        if not email.endswith("@iztapalapa.tecnm.mx"):
            flash("El correo debe pertenecer al dominio @iztapalapa.tecnm.mx", "danger")
            return redirect(url_for("auth.crear_estudiante"))

        session["registro"] = {
            "rol": "alumno",
            "nombre": f"{nombre} {apellido}",
            "email": email,
            "matricula": matricula,
            "password": password,
        }
        return redirect(url_for("auth.crear_cuenta_vehiculo"))

    return render_template("crear_estudiante.html")

# ----------------- PROFESOR -----------------
@auth.route("/crearprofesor", methods=["GET", "POST"])
def crear_profesor():
    if request.method == "POST":
        nombre = request.form["nombre"]
        apellido = request.form["apellido"]
        correo = request.form["correo"]
        departamento = request.form["departamento"]
        password = request.form["password"]

        if not correo.endswith("@iztapalapa.tecnm.mx"):
            flash("El correo debe pertenecer al dominio @iztapalapa.tecnm.mx", "danger")
            return redirect(url_for("auth.crear_profesor"))

        session["registro"] = {
            "rol": "profesor",
            "nombre": f"{nombre} {apellido}",
            "email": correo,
            "departamento": departamento,
            "password": password,
        }
        return redirect(url_for("auth.crear_cuenta_vehiculo"))

    return render_template("crear_profesor.html")

# ----------------- VISITANTE -----------------
@auth.route("/crearvisitante", methods=["GET", "POST"])
def crear_visitante():
    if request.method == "POST":
        nombre = request.form["nombre"]
        apellido = request.form["apellido"]
        email = request.form["email"]
        telefono = request.form["telefono"]
        password = request.form["password"]

        session["registro"] = {
            "rol": "visitante",
            "nombre": f"{nombre} {apellido}",
            "email": email,
            "telefono": telefono,
            "password": password,
        }
        return redirect(url_for("auth.crear_cuenta_vehiculo"))

    return render_template("crear_visitante.html")

# ----------------- VEHÍCULO (PASO FINAL) -----------------
@auth.route("/crearcuentavehiculo", methods=["GET", "POST"])
def crear_cuenta_vehiculo():
    if request.method == "POST":
        tipo = request.form.get("tipo")
        marca = request.form.get("marca")
        modelo = request.form.get("modelo")
        anio = request.form.get("anio")
        placa = request.form.get("placa")
        color = request.form.get("color")

        datos = session.get("registro")
        if not datos:
            flash("Error: sesión expirada. Intenta nuevamente.", "danger")
            return redirect(url_for("auth.crear_cuenta"))

        existente = Usuario.query.filter_by(correo=datos["email"]).first()
        if existente:
            flash("Ese correo ya está registrado. Intenta iniciar sesión o usa otro correo.", "warning")
            return redirect(url_for("auth.crear_cuenta"))

        try:
            # Crear nuevo usuario
            nuevo_usuario = Usuario(
                nombre=datos["nombre"],
                correo=datos["email"],
                contrasenia=generate_password_hash(datos["password"]),
                telefono=datos.get("telefono"),
                rol=datos["rol"],
                matricula=datos.get("matricula"),
                pago_activo=False,
                estado='pendiente'
            )
            db.session.add(nuevo_usuario)
            db.session.commit()  # Guardar para obtener id_usuario

            # Crear vehículo relacionado
            vehiculo = Vehiculo(
                id_usuario=nuevo_usuario.id_usuario,
                tipo_vehiculo=tipo,
                placa=placa,
                marca=marca,
                modelo=modelo,
                color=color,
                anio=int(anio)
            )
            db.session.add(vehiculo)
            db.session.commit()

            session.pop("registro", None)
            return redirect(url_for("auth.registro_enviado"))

        except IntegrityError:
            db.session.rollback()
            flash("El correo ya está en uso. Usa otro o inicia sesión.", "danger")
            return redirect(url_for("auth.crear_cuenta"))

    return render_template("crearcuentavehiculo.html")

# ----------------- LOGIN -----------------
@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        correo = request.form.get("correo")
        contrasenia = request.form.get("contrasenia")
        rol = request.form.get("rol")

        print (correo)
        print (contrasenia)
        # Validar que haya rol seleccionado
        if not rol:
            flash("Por favor, selecciona un rol antes de iniciar sesión.", "warning")
            return redirect(url_for("auth.login"))

        # Buscar usuario con el correo y rol indicados
        user = Usuario.query.filter_by(correo=correo, rol=rol).first()

        # Validar existencia y contraseña
        if user and check_password_hash(user.contrasenia, contrasenia):

            # 🔹 Validar si el usuario está pendiente
            if user.estado == "pendiente":
                flash("Tu cuenta aún no ha sido aprobada por el administrador. Por favor, espera la confirmación.", "warning")
                return redirect(url_for("auth.login"))
            # Guardar sesión
            session["usuario_id"] = user.id_usuario
            session["usuario_nombre"] = user.nombre
            session["usuario_rol"] = user.rol

            flash(f"Bienvenido {user.nombre} ({user.rol.capitalize()})", "success")

            # Redirigir según el rol
            if user.rol == "administrador":
                return redirect(url_for("admin.admin_resumen"))  
            elif user.rol == "profesor":
                return redirect(url_for("auth.codigo_qr"))  
            elif user.rol == "alumno":
                return redirect(url_for("auth.codigo_qr"))
            elif user.rol == "visitante":
                return redirect(url_for("auth.codigo_qr"))
            else:
                return redirect(url_for("index"))  
        else:
            flash("Correo, contraseña o rol incorrectos.", "danger")
            return redirect(url_for("auth.login"))

    return render_template("inicio_de_sesion.html")


# ----------------- REGISTRO ENVIADO -----------------
@auth.route("/registroenviado")
def registro_enviado():
    return render_template("registroenviado.html")

# ----------------- VER CÓDIGO QR -----------------
@auth.route('/codigo_qr')
@login_required
@rol_requerido('alumno', 'profesor', 'visitante')
def codigo_qr():
    usuario = Usuario.query.get(session['usuario_id'])
    vehiculo = Vehiculo.query.filter_by(id_usuario=usuario.id_usuario).first()

    qr_data = (
        f"Usuario: {usuario.nombre}\n"
        f"Tipo: {usuario.rol}\n"
        f"Vehículo: {vehiculo.marca} {vehiculo.modelo}\n"
        f"Placa: {vehiculo.placa}\n"
        f"ID: {vehiculo.id_vehiculo}"
    )

    qr_img = qrcode.make(qr_data)
    img_io = io.BytesIO()
    qr_img.save(img_io, 'PNG')
    img_io.seek(0)

    import base64
    qr_base64 = base64.b64encode(img_io.getvalue()).decode('utf-8')

    return render_template('codigo_qr.html', usuario=usuario, vehiculo=vehiculo, qr_image=qr_base64)

# ----------------- LOGOUT -----------------
@auth.route('/logout', methods=['GET', 'POST'])
def logout():
    session.clear()
    response = redirect(url_for('auth.login'))

    # Evitar que las páginas se guarden en caché
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"

    flash("Sesión cerrada correctamente.", "info")
    return response