from db_config import db

class EspacioEstacionamiento(db.Model):
    __tablename__ = "espaciosestacionamiento"

    id_espacio = db.Column(db.Integer, primary_key=True)
    ubicacion = db.Column(db.String(10), unique=True, nullable=False)
    estado = db.Column(db.String(20), nullable=False)
    tipo_espacio = db.Column(db.String(20), nullable=False)

    registros = db.relationship("Registro", backref="espacio", cascade="all, delete-orphan")
