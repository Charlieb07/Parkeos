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

    # Actividades recientes (ejemplo)
    actividades = db.session.query(Usuario.nombre, Usuario.matricula, Usuario.pago_activo).limit(5).all()

    # Enviar datos al HTML
    return render_template(
        'admin_resumen.html',
        total_usuarios=total_usuarios,
        total_vehiculos=total_vehiculos,
        espacios_ocupados=espacios_ocupados,
        espacios_totales=espacios_totales,
        porcentaje_ocupacion=porcentaje_ocupacion,
        actividades=actividades
    )