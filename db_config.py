import psycopg2

def conectar():
    try:
        # Datos de conexión
        conexion = psycopg2.connect(
            host="localhost",       # Servidor
            port="5432",            # Puerto por defecto
            database="mi_base",     # Nombre de la base de datos
            user="mi_usuario",      # Usuario de PostgreSQL
            password=" " # Contraseña
        )
        
        # Crear un cursor
        cursor = conexion.cursor()

        # Ejecutar una consulta
        cursor.execute("SELECT version();")

        # Obtener resultados
        resultado = cursor.fetchone()
        print("Versión de PostgreSQL:", resultado)

        # Cerrar cursor y conexión
        cursor.close()
        conexion.close()

    except Exception as e:
        print("Error en la conexión:", e)

if __name__ == "__main__":
    conectar()
