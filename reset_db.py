from sqlalchemy import text
from app.database import Base, engine
import app.models


def reset_database():
    print("Eliminando base de datos completa...")

    # Conectar sin seleccionar una base de datos específica
    from sqlalchemy import create_engine
    import os
    from dotenv import load_dotenv

    load_dotenv()

    # Obtener la URL sin el nombre de la base de datos
    db_url = os.getenv("DATABASE_URL")
    # Remover el nombre de la base de datos de la URL
    base_url = db_url.rsplit('/', 1)[0]

    temp_engine = create_engine(base_url)

    with temp_engine.connect() as conn:
        # Habilitar el modo de ejecución sin transacción
        conn = conn.execution_options(isolation_level="AUTOCOMMIT")
        conn.execute(text("DROP DATABASE IF EXISTS bussdesk_db"))
        print("Base de datos eliminada")
        conn.execute(text("CREATE DATABASE bussdesk_db"))
        print("Base de datos creada")

    temp_engine.dispose()

    # Ahora crear todas las tablas
    print("Creando todas las tablas...")
    Base.metadata.create_all(bind=engine)
    print("¡Base de datos reiniciada exitosamente!")


if __name__ == "__main__":
    reset_database()