from db_config import db

class Usuario(db.Model):
    __tablename__ = "usuarios"
    
    id_usuario = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(100), unique=True, nullable=False)
    contrasenia = db.Column(db.String(250), nullable=False)
    telefono = db.Column(db.String(20))
    rol = db.Column(db.String(20), nullable=False)
    matricula = db.Column(db.Integer, nullable=True)
    pago_activo = db.Column(db.Boolean, default=False)

    estado = db.Column(db.String(20), default='pendiente')

    vehiculos = db.relationship("Vehiculo", backref="usuario", cascade="all, delete-orphan")