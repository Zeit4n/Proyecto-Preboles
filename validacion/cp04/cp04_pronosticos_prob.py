import logging
logger = logging.getLogger(__name__)
from cp04_datos_diarios import datos_diarios, sunrises, sunsets
from cp04_modelo_ml import calcular_probabilidades
import pandas as pd

#Variables meteorológicas diarias en torno a amanecer (sunrises) y atardecer (sunsets)
logging.info("--- Transformando datos para arreboles de amanecer ---")
sunrises_diarios = datos_diarios(sunrises)
logging.info("--- Transformación de datos completa para arreboles de amanecer ---")

'''print(sunrises_diarios.to_string(
    index=False,
    justify='center',
    col_space=12
))'''


logging.info("--- Transformando datos para arreboles de atardecer ---")
sunsets_diarios = datos_diarios(sunsets)
logging.info("--- Transformación de datos completa para arreboles de atardecer ---")

'''print(sunsets_diarios.to_string(
    index=False,
    justify='center',
    col_space=12
))'''

vars_meteo_model = ['elev','cloudsLow','cloudsMid','cloudsHigh','humidity',
                     'pressure','irradiance','kind','cloudm_cloudh']

var_sunrises = sunrises_diarios[vars_meteo_model]
var_sunsets = sunsets_diarios[vars_meteo_model]

sunrises_diarios['probs'] = calcular_probabilidades(var_sunrises)
sunsets_diarios['probs'] = calcular_probabilidades(var_sunsets)
logging.info("Probabilidades inferidas para hoy")

pronosticos_prob = pd.concat([sunrises_diarios, sunsets_diarios], ignore_index= True)

pronosticos_prob_bbdd = pronosticos_prob[['location', 'date', 'kind', 'probs']]
logging.info("Selección de variables para exportar a base de datos.")
print(pronosticos_prob_bbdd.to_string(
    index=False,
    justify='center',
    col_space=12
))