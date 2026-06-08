# persistencia.py
"""
Módulo de Persistencia - TP Algoritmos y Estructuras de Datos II (FP-UNA)
Se encarga de guardar y cargar el estado del torneo en un archivo JSON nativo.
"""
import json
import os
from modelos import Torneo, Equipo, Partido

ARCHIVO_DATOS = "datos_mundial2026.json"

def guardar_torneo(torneo: Torneo):
    """
    Serializa el objeto Torneo y lo guarda en un archivo JSON.
    Convierte las estructuras de objetos a diccionarios nativos.
    """
    estructura_json = {
        "nombre": torneo.nombre,
        "fecha_inicio": torneo.fecha_inicio,
        "fecha_fin": torneo.fecha_fin,
        "configuracion_cerrada": torneo.configuracion_cerrada,
        "equipos": {},
        "partidos": {}
    }
    
    # Guardar atributos de los equipos
    for id_eq, eq in torneo.equipos.items():
        estructura_json["equipos"][id_eq] = {
            "id_equipo": eq.id_equipo,
            "pais": eq.pais,
            "abreviatura": eq.abreviatura,
            "prefijo_telefonico": eq.prefijo_telefonico,
            "grupo": eq.grupo,
            "partidos_jugados": eq.partidos_jugados,
            "partidos_ganados": eq.partidos_ganados,
            "partidos_empatados": eq.partidos_empatados,
            "partidos_perdidos": eq.partidos_perdidos,
            "goles_a_favor": eq.goles_a_favor,
            "goles_en_contra": eq.goles_en_contra,
            "diferencia_goles": eq.diferencia_goles,
            "puntos": eq.puntos,
            "maximo_avance": eq.maximo_avance
        }
        
    # Guardar atributos de los partidos
    for id_part, part in torneo.partidos.items():
        estructura_json["partidos"][str(id_part)] = {
            "id_partido": part.id_partido,
            "fecha": part.fecha,
            "hora": part.hora,
            "lugar": part.lugar,
            "id_equipo1": part.id_equipo1,
            "id_equipo2": part.id_equipo2,
            "fase": part.fase,
            "goles_equipo1": part.goles_equipo1,
            "goles_equipo2": part.goles_equipo2,
            "penales_equipo1": part.penales_equipo1,
            "penales_equipo2": part.penales_equipo2,
            "jugado": part.jugado
        }
        
    with open(ARCHIVO_DATOS, 'w', encoding='utf-8') as f:
        json.dump(estructura_json, f, indent=4, ensure_ascii=False)


def cargar_torneo() -> Torneo:
    """
    Lee el archivo JSON (si existe) y reconstruye el estado del objeto Torneo.
    Si el archivo no existe, inicializa un Torneo vacío por defecto.
    """
    if not os.path.exists(ARCHIVO_DATOS):
        # Torneo por defecto si es la primera vez que se abre la app
        return Torneo("Copa Mundial de la FIFA 2026", "11/06/2026", "19/07/2026")
        
    with open(ARCHIVO_DATOS, 'r', encoding='utf-8') as f:
        datos = json.load(f)
        
    # Reconstruir la entidad raíz Torneo
    torneo = Torneo(datos["nombre"], datos["fecha_inicio"], datos["fecha_fin"])
    torneo.configuracion_cerrada = datos["configuracion_cerrada"]
    
    # Reconstruir los objetos de la clase Equipo
    for id_eq, d_eq in datos["equipos"].items():
        eq = Equipo(
            id_equipo=d_eq["id_equipo"],
            pais=d_eq["pais"],
            abreviatura=d_eq["abreviatura"],
            prefijo_telefonico=d_eq["prefijo_telefonico"],
            grupo=d_eq["grupo"]
        )
        # Restaurar las estadísticas calculadas
        eq.partidos_jugados = d_eq["partidos_jugados"]
        eq.partidos_ganados = d_eq["partidos_ganados"]
        eq.partidos_empatados = d_eq["partidos_empatados"]
        eq.partidos_perdidos = d_eq["partidos_perdidos"]
        eq.goles_a_favor = d_eq["goles_a_favor"]
        eq.goles_en_contra = d_eq["goles_en_contra"]
        eq.diferencia_goles = d_eq["diferencia_goles"]
        eq.puntos = d_eq["puntos"]
        eq.maximo_avance = d_eq["maximo_avance"]
        
        torneo.equipos[id_eq] = eq
        
        # Agrupar también en el diccionario de grupos internos
        if eq.grupo not in torneo.grupos:
            torneo.grupos[eq.grupo] = []
        torneo.grupos[eq.grupo].append(eq)
        
    # Reconstruir los objetos de la clase Partido
    for id_part, d_part in datos["partidos"].items():
        part = Partido(
            id_partido=d_part["id_partido"],
            fecha=d_part["fecha"],
            hora=d_part["hora"],
            lugar=d_part["lugar"],
            id_equipo1=d_part["id_equipo1"],
            id_equipo2=d_part["id_equipo2"],
            fase=d_part["fase"]
        )
        part.goles_equipo1 = d_part["goles_equipo1"]
        part.goles_equipo2 = d_part["goles_equipo2"]
        part.penales_equipo1 = d_part["penales_equipo1"]
        part.penales_equipo2 = d_part["penales_equipo2"]
        part.jugado = d_part["jugado"]
        
        torneo.partidos[int(id_part)] = part
        
    return torneo