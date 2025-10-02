CREATE TABLE Usuarios (
    id_usuario SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) UNIQUE NOT NULL,
    contrasenia VARCHAR(50) NOT NULL,
    telefono VARCHAR(20),
    rol VARCHAR(20) NOT NULL
);


INSERT INTO Usuarios (nombre, correo, contrasenia, telefono, rol)
VALUES 
('Juan Pérez', 'juan.perez@escuela.edu', '123perez', '+1(555) 123-4567', 'alumno'),
('María García', 'm.garcia@escuela.edu', 'm.aria', '+1(555) 234-5678', 'maestro'),
('Carlos López', 'carlos.l@email.com', 'carl123', '+1(555) 345-6789', 'visitante');

CREATE TABLE Vehiculos (
    id_vehiculo SERIAL PRIMARY KEY,
    id_usuario INT NOT NULL REFERENCES Usuarios(id_usuario) ON DELETE CASCADE,
    tipo_vehiculo VARCHAR(50) NOT NULL,
    placa VARCHAR(20) UNIQUE NOT NULL,
    marca VARCHAR(50) NOT NULL,
    modelo VARCHAR(50) NOT NULL,
    color VARCHAR(20),
    anio INT
);

INSERT INTO Vehiculos (id_usuario, tipo_vehiculo, placa, marca, modelo, color, anio)
VALUES
(1, 'auto', 'ABC-12345', 'Toyota', 'Camry', 'Azul', 2020),
(2, 'auto', 'XYZ-5678', 'Honda', 'Civic', 'Blanco', 2023),
(3, 'motocicleta', 'DEF-9012', 'Yamaha', 'R15', 'Azul', 2014);


CREATE TABLE EspaciosEstacionamiento (
    id_espacio SERIAL PRIMARY KEY,
    ubicacion VARCHAR(10) UNIQUE NOT NULL,
    estado VARCHAR(20) NOT NULL,
    tipo_espacio VARCHAR(20) NOT NULL
);

INSERT INTO EspaciosEstacionamiento (ubicacion, estado, tipo_espacio)
VALUES
('C1', 'disponible', 'alumno'),
('B1', 'disponible', 'maestro'),
('A2', 'disponible', 'visitante');


CREATE TABLE Registros (
    id_registro SERIAL PRIMARY KEY,
    id_vehiculo INT NOT NULL REFERENCES Vehiculos(id_vehiculo) ON DELETE CASCADE,
    id_espacio INT NOT NULL REFERENCES EspaciosEstacionamiento(id_espacio),
    fecha_registro DATE NOT NULL,
    estado VARCHAR(20) NOT NULL
);

INSERT INTO Registros (id_vehiculo, id_espacio, fecha_registro, estado)
VALUES
(1, 1, '2024-01-14', 'activa'),
(2, 2, '2024-01-13', 'activa'),
(3, 3, '2024-01-11', 'activa');


CREATE TABLE Pagos (
    id_pago SERIAL PRIMARY KEY,
    id_registro INT NOT NULL REFERENCES Registros(id_registro) ON DELETE CASCADE,
    monto NUMERIC(10,2) NOT NULL,
    fecha_pago DATE NOT NULL,
    metodo_pago VARCHAR(20) NOT NULL
);

INSERT INTO Pagos (id_registro, monto, fecha_pago, metodo_pago)
VALUES
(1, 50.00, '2025-09-28', 'tarjeta'),
(2, 50.00, '2025-09-28', 'efectivo'),
(3, 50.00, '2025-09-28', 'transferencia');


CREATE TABLE HistorialAccesos (
    id_acceso SERIAL PRIMARY KEY,
    id_vehiculo INT NOT NULL REFERENCES Vehiculos(id_vehiculo),
    hora_entrada TIMESTAMP NOT NULL,
    hora_salida TIMESTAMP
);

INSERT INTO HistorialAccesos (id_vehiculo, hora_entrada, hora_salida)
VALUES
(1, '2025-09-28 07:50:00', '2025-09-28 10:10:00'),
(2, '2025-09-28 08:45:00', '2025-09-28 11:15:00'),
(3, '2025-09-28 08:45:00', '2025-09-28 03:25:00');

select * from HistorialAccesos
select * from Usuarios
select * from Vehiculos
select * from EspaciosEstacionamiento
select * from Registros
select * from Pagos 
delete from  EspaciosEstacionamiento 
where id_espacio = 3;
update EspaciosEstacionamiento
set ubicacion = 'A1'
where id_espacio = 3;