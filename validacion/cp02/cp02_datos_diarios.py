import logging
logger = logging.getLogger(__name__)

from astral.sun import sun
from pvlib import solarposition
from cp02_momentos_solares import ubicaciones, momentos
from cp02_extraccion_api import pronosticos
import pandas as pd

sunrises = {ciudad: tiempos[:2] for ciudad, tiempos in momentos.items()}
sunsets = {ciudad: tiempos[2:] for ciudad, tiempos in momentos.items()}

def datos_diarios(eventos):
    columnas = ["date",	"relative_humidity_2m",	"cloud_cover_low",
                "cloud_cover_mid",	"cloud_cover_high",	"pressure_msl",	"shortwave_radiation",
                "elev", "location", "hour", 'kind', 'cloudm_cloudh']
    
    eventos_df = pd.DataFrame(columns=columnas)    

    for ubicacion, momentos in eventos.items():
        data = pronosticos[ubicacion]
        horas = data['date'].dt.strftime("%H:%M")
        registro = data[(horas == momentos[0]) | (horas == momentos[1])]
        logging.info("Registros de arrebol seleccionados")
        '''logging.info(registro.to_string(
            index=False,
            justify='center',
            col_space=15
        ))'''
        print(registro.to_string(
            index=False,
            justify='center',
            col_space=12
        ))

        #Calculamos la elevación del ángulo solar en la hora dada
        registro['elev'] = registro.apply(
            lambda fila: solarposition.get_solarposition(
                time=fila['date'],
                latitude=ubicaciones[ubicacion]["lat"],
                longitude=ubicaciones[ubicacion]["lon"],
                pressure=fila['pressure_msl']*100
            )['apparent_elevation'].iloc[0],
            axis=1
        )
        logging.info("Elevación solar calculada para los registros.")
        '''logging.info(registro[['date','elev']].to_string(
            index=False,
            justify='center',
            col_space=15
        ))'''
        print(registro[['date','elev']].to_string(
            index=False,
            justify='center',
            col_space=12
        ))

        if momentos[0] == momentos[1]:
            registro['location'] = ubicacion
            registro['hour'] = momentos[0]
            if eventos == sunrises:
                registro['kind'] = 0
            else:
                registro['kind'] = 1
        
        elif momentos[0] != momentos[1]:
            registro['location'] = [ubicacion, ubicacion]
            registro['hour'] = [momentos[0], momentos[1]]
            if eventos == sunrises:
                registro['kind'] = [0, 0]
            else:
                registro['kind'] = [1, 1]
        logging.info("Ubicación y hora asignada a los registros")
        '''logging.info(registro[['date','elev','location','hour']].to_string(
            index=False,
            justify='center',
            col_space=15
        ))'''
        print(registro[['date','elev','location','hour']].to_string(
            index=False,
            justify='center',
            col_space=12
        ))

        
        registro['cloudm_cloudh'] = registro['cloud_cover_mid']*registro['cloud_cover_high']
        eventos_df = pd.concat([eventos_df, registro], ignore_index= True)
        logging.info("Variable de interacción creada")
        '''logging.info(registro[['date','elev','location','hour','cloudm_cloudh']].to_string(
            index=False,
            justify='center',
            col_space=15
        ))'''
        print(registro[['date','elev','location','hour','cloudm_cloudh']].to_string(
            index=False,
            justify='center',
            col_space=12
        ))

    eventos_df.rename(columns ={'cloud_cover_low':'cloudsLow',
                                'cloud_cover_mid':'cloudsMid',
                                'cloud_cover_high':'cloudsHigh',
                                'relative_humidity_2m':'humidity',
                                'pressure_msl':'pressure',
                                'shortwave_radiation':'irradiance'
                                }, inplace=True)
    
    return eventos_df