import logging
logger = logging.getLogger(__name__)
import json
from pathlib import Path
from zoneinfo import ZoneInfo
from datetime import datetime
from cp04_calculo_momentos import posiciones_solares, hora_mas_cercana

ruta = Path(__file__).parent / "cp04_ubicaciones.json"

with open(ruta, "r", encoding="utf-8") as archivo:
    ubicaciones = json.load(archivo)

momentos = {}
for ciudad, datos in ubicaciones.items():
    tiempos = posiciones_solares(ciudad, datos["lat"], datos["lon"], datos["timezone"])
    # Convertir cada datetime a string "HH:MM" y encontrar hora más cercana
    #momentos[ciudad] = [t.strftime("%H:%M") for t in tiempos]
    momentos[ciudad] = [hora_mas_cercana(t.strftime("%H:%M")) for t in tiempos]

logger.info("Horas en punto cercanas a arreboles calculadas para todas las ubicaciones.")