import cp01_config_logging
import logging
logger = logging.getLogger(__name__)
import openmeteo_requests

import pandas as pd
import requests_cache
from retry_requests import retry
from datetime import datetime
from zoneinfo import ZoneInfo
import json
from pathlib import Path

ruta = Path(__file__).parent / "cp01_ubicaciones.json"

with open(ruta, "r", encoding="utf-8") as archivo:
    ubicaciones = json.load(archivo)

# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

# Make sure all required weather variables are listed here
# The order of variables in hourly or daily is important to assign them correctly below
# Forecast para pronósticos - NOS SIRVE
logger.info(
    "Comenzando fase de extracción de datos de la API de Open-Meteo.",
)
url = "https://api.open-meteo.com/v1/forecast"

#Variables que extraeremos de Open-Meteo
variables = [
    "relative_humidity_2m",
    "cloud_cover_low",
    "cloud_cover_mid",
    "cloud_cover_high",
    "pressure_msl",
    "shortwave_radiation"
]

#Diccionario que almacena los DataFrame obtenidos en cada localidad
pronosticos = {}

lugar = 'Mejillones'
lat = ubicaciones[lugar]['lat']
lon = ubicaciones[lugar]['lon']
tz = ubicaciones[lugar]['timezone']

logger.info(
    "Se extraerán datos para Mejillones con latitud %.4f, longitud %.4f y zona horaria %s.",
    lat,
    lon,
    tz
)

hoy = datetime.now(ZoneInfo(tz)).date()

params = {
    "latitude": lat,
    "longitude": lon,
    "hourly": "relative_humidity_2m,cloud_cover_low,cloud_cover_mid,cloud_cover_high,pressure_msl,shortwave_radiation",
    "start_hour": f"{hoy}T00:00",
    "end_hour": f"{hoy}T23:00",
    "timezone": tz
}
logger.info("Solicitando datos a la API de Open-Meteo...")
responses = openmeteo.weather_api(url, params = params)
logger.info("Datos obtenidos.")
response = responses[0]
hourly = response.Hourly()
logger.info("Convirtiendo a serie de tiempo...")
data = {
"date": pd.date_range(
    start=pd.to_datetime(hourly.Time(), unit="s", utc=True),
    end=pd.to_datetime(hourly.TimeEnd(), unit="s", utc=True),
    freq=pd.Timedelta(seconds=hourly.Interval()),
    inclusive="left"
    )
}
logger.info("Conversión lista.")
#Convertimos los datos
for i, variable in enumerate(variables):
    data[variable] = hourly.Variables(i).ValuesAsNumpy()

#Creamos DataFrame
hourly_dataframe = pd.DataFrame(data = data)

# Convertimos fechas a la zona horaria de la localidad
hourly_dataframe["date"] = (
    hourly_dataframe["date"].dt.tz_convert(tz)
)

pronosticos[lugar] = hourly_dataframe

logger.info("Datos para Mejillones.")
logger.info(pronosticos[lugar])