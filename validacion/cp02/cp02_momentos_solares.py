import logging
logger = logging.getLogger(__name__)
import json
from pathlib import Path
from zoneinfo import ZoneInfo
from datetime import datetime
from cp02_calculo_momentos import posiciones_solares, hora_mas_cercana

ruta = Path(__file__).parent / "cp02_ubicaciones.json"

with open(ruta, "r", encoding="utf-8") as archivo:
    ubicaciones = json.load(archivo)

momentos = {}
for ciudad, datos in ubicaciones.items():
    if ciudad == 'Mejillones':
        tiempos = posiciones_solares(ciudad, datos["lat"], datos["lon"], datos["timezone"])
        # Convertir cada datetime a string "HH:MM" y encontrar hora más cercana
        #momentos[ciudad] = [t.strftime("%H:%M") for t in tiempos]
        momentos[ciudad] = [hora_mas_cercana(t.strftime("%H:%M")) for t in tiempos]
        break
    else:
        pass

logger.info("Horas en punto cercanas a arreboles calculadas para Mejillones.")
logger.info(f"Horas de arrebol de amanecer: {momentos["Mejillones"][:2]}")
logger.info(f"Horas de arrebol de atardecer: {momentos["Mejillones"][2:]}")