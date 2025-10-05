from db_config import db


class Vehiculo(db.Model):
    __tablename__ = "vehiculos"

    id_vehiculo = db.Column(db.Integer, primary_key=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False)
    tipo_vehiculo = db.Column(db.String(50), nullable=False)
    placa = db.Column(db.String(20), unique=True, nullable=False)
    marca = db.Column(db.String(50), nullable=False)
    modelo = db.Column(db.String(50), nullable=False)
    color = db.Column(db.String(20))
    anio = db.Column(db.Integer)

    registros = db.relationship("Registro", backref="vehiculo", cascade="all, delete-orphan")
    accesos = db.relationship("HistorialAcceso", backref="vehiculo", cascade="all, delete-orphan")
