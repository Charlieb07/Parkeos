from flask import session, redirect, url_for, flash, Blueprint, render_template
from models.user import Usuario
from models.vehiculo import Vehiculo
from models.parking import EspacioEstacionamiento
from routes.auth import login_required
from functools import wraps
from app import db

admin_bp = Blueprint('admin', __name__)

# ----------------- DECORADOR DE ADMINISTRADOR -----------------
def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'usuario_id' not in session:
            flash("Por favor, inicia sesión para continuar.", "warning")
            return redirect(url_for('auth.login'))
        if session.get('usuario_rol') != 'administrador':
            flash("No tienes permiso para acceder a esta página.", "danger")
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return wrapper


# ----------------- RESUMEN ADMINISTRATIVO -----------------
@admin_bp.route('/adminresumen')
@login_required
@admin_required
def admin_resumen():
    total_usuarios = Usuario.query.count()
    total_vehiculos = Vehiculo.query.count()
    espacios_totales = EspacioEstacionamiento.query.count()
    espacios_ocupados = EspacioEstacionamiento.query.filter_by(estado='ocupado').count()
    porcentaje_ocupacion = (espacios_ocupados / espacios_totales * 100) if espacios_totales > 0 else 0

    actividades = db.session.query(
        Usuario.nombre, Usuario.rol, Usuario.pago_activo
    ).order_by(Usuario.id_usuario.desc()).limit(5).all()

    return render_template(
        'admin_resumen.html',
        total_usuarios=total_usuarios,
        total_vehiculos=total_vehiculos,
        espacios_ocupados=espacios_ocupados,
        espacios_totales=espacios_totales,
        porcentaje_ocupacion=porcentaje_ocupacion,
        actividades=actividades
    )


# ----------------- APROBACIONES -----------------
@admin_bp.route('/admin/aprobaciones')
@login_required
@admin_required
def panel_resumen():
    pendientes = Usuario.query.filter_by(estado='pendiente').all()
    aprobados = Usuario.query.filter_by(estado='aprobado').all()
    rechazados = Usuario.query.filter_by(estado='rechazado').all()

    return render_template(
        'panel_de_resumen.html',
        pendientes=pendientes,
        aprobados=aprobados,
        rechazados=rechazados
    )


@admin_bp.route('/admin/aprobar/<int:id>', methods=['POST'])
@login_required
@admin_required
def aprobar_usuario(id):
    usuario = Usuario.query.get_or_404(id)
    usuario.estado = 'aprobado'
    db.session.commit()
    flash(f"Usuario {usuario.nombre} aprobado con éxito.", "success")
    return redirect(url_for('admin.panel_resumen'))


@admin_bp.route('/admin/rechazar/<int:id>', methods=['POST'])
@login_required
@admin_required
def rechazar_usuario(id):
    usuario = Usuario.query.get_or_404(id)
    usuario.estado = 'rechazado'
    db.session.commit()
    flash(f"Usuario {usuario.nombre} ha sido rechazado.", "danger")
    return redirect(url_for('admin.panel_resumen'))


# ----------------- VEHÍCULOS -----------------
@admin_bp.route('/vehiculos')
@login_required
@admin_required
def vehiculos():
    vehiculos = Vehiculo.query.all()
    return render_template('vehiculos.html', vehiculos=vehiculos)
