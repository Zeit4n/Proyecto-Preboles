import cp06_config_logging 
import logging
logger = logging.getLogger(__name__)

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, types, text
import pandas as pd

load_dotenv()

db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")

# Conexión a PostgreSQL
registro_test = pd.DataFrame({
    'id_ubicacion': [14],
    'fecha_hora': [pd.to_datetime("2026-11-20 06:00:00-03")],
    'tipo_arrebol': [0],
    'prob': [0.81]
})

logging.info("Registro de prueba: ")
print(registro_test.to_string(
    index=False,
    justify='center',
    col_space=12
))

try:
    logging.info("Estableciendo conexión con base de datos")
    engine = create_engine(
            f"postgresql+psycopg2://{db_user}:{db_password}@localhost:5432/preboles"
    )
    logging.info("Conexión establecida")

    try: 
        registro_test.to_sql(
            "pronosticos",
            engine,
            if_exists="append",
            index=False,
            dtype={
                "fecha_hora": types.DateTime(timezone=True)
            }
        )
        logging.info("Registro almcenado en la tabla 'pronosticos' de la base de datos de préboles")
    except Exception as e:
        logging.info(f"Error al ingresar el registro en la tabla pronóstico: {e}")

except Exception as e:
    print(f"Error al conectar a la base de datos: {e}")



