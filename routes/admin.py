from flask import request, redirect, url_for, flash
from flask import Blueprint, render_template
from models.user import Usuario
from models.vehiculo import Vehiculo
from models.parking import EspacioEstacionamiento
from app import db

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/adminresumen')
def admin_resumen():
    # Consultas
    total_usuarios = Usuario.query.count()
    total_vehiculos = Vehiculo.query.count()
    espacios_totales = EspacioEstacionamiento.query.count()
    espacios_ocupados = EspacioEstacionamiento.query.filter_by(estado='ocupado').count()
    porcentaje_ocupacion = (espacios_ocupados / espacios_totales * 100) if espacios_totales > 0 else 0

    # Actividades recientes 
    actividades = db.session.query(Usuario.nombre, Usuario.rol, Usuario.pago_activo).order_by(Usuario.id_usuario.desc()).limit(5).all()

    # Enviar datos 
    return render_template(
        'admin_resumen.html',
        total_usuarios=total_usuarios,
        total_vehiculos=total_vehiculos,
        espacios_ocupados=espacios_ocupados,
        espacios_totales=espacios_totales,
        porcentaje_ocupacion=porcentaje_ocupacion,
        actividades=actividades
    )

# ----------------- Aprobaciones-----------------
@admin_bp.route('/admin/aprobaciones')
def panel_resumen():
    # Trae los usuarios pendientes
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
def aprobar_usuario(id):
    usuario = Usuario.query.get_or_404(id)
    usuario.estado = 'aprobado'
    db.session.commit()
    flash(f"Usuario {usuario.nombre} aprobado con éxito.", "success")
    return redirect(url_for('admin.panel_resumen'))

@admin_bp.route('/admin/rechazar/<int:id>', methods=['POST'])
def rechazar_usuario(id):
    usuario = Usuario.query.get_or_404(id)
    usuario.estado = 'rechazado'
    db.session.commit()
    flash(f"Usuario {usuario.nombre} ha sido rechazado.", "danger")
    return redirect(url_for('admin.panel_resumen'))

# ----------------- Vehículos-----------------

@admin_bp.route('/vehiculos')
def vehiculos():
    # Obtener todos los vehículos registrados
    vehiculos = Vehiculo.query.all()
    return render_template('vehiculos.html', vehiculos=vehiculos)