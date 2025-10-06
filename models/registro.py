from db_config import db

class Registro(db.Model):
    __tablename__ = "registros"

    id_registro = db.Column(db.Integer, primary_key=True)
    id_vehiculo = db.Column(db.Integer, db.ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    id_espacio = db.Column(db.Integer, db.ForeignKey("espaciosestacionamiento.id_espacio"), nullable=False)
    fecha_registro = db.Column(db.Date, nullable=False)
    estado = db.Column(db.String(20), nullable=False)
