import cp02_config_logging
import logging
logger = logging.getLogger(__name__)
from cp02_datos_diarios import datos_diarios, sunrises, sunsets
import pandas as pd

#Variables meteorológicas diarias en torno a amanecer (sunrises) y atardecer (sunsets)
logging.info("--- Transformando datos para arreboles de amanecer ---")
sunrises_diarios = datos_diarios(sunrises)
logging.info("--- Transformación de datos completa para arreboles de amanecer ---")
'''logging.info(sunrises_diarios.to_string(
            index=False,
            justify='center',
            col_space=15
        ))'''
print(sunrises_diarios.to_string(
    index=False,
    justify='center',
    col_space=12
))


logging.info("--- Transformando datos para arreboles de atardecer ---")
sunsets_diarios = datos_diarios(sunsets)
logging.info("--- Transformación de datos completa para arreboles de atardecer ---")
'''logging.info(sunsets_diarios.to_string(
            index=False,
            justify='center',
            col_space=15
        ))'''
print(sunsets_diarios.to_string(
    index=False,
    justify='center',
    col_space=12
))