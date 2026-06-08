# algoritmos.py
"""
Módulo de Algoritmos - TP Algoritmos y Estructuras de Datos II (FP-UNA)
Contiene la lógica de ordenamiento y desempate oficial según el pliego del TP.
"""
from modelos import Equipo

def ordenar_tabla_posiciones(lista_equipos: list) -> list:
    """
    Ordena los equipos de un grupo según los criterios del enunciado:
    1. Mayor cantidad de puntos.
    2. Mejor diferencia de goles.
    3. Mayor cantidad de goles marcados.
    
    Usa el ordenamiento estable de Python (Timsort) con una clave compuesta.
    Multiplicamos por -1 porque sorted() ordena de menor a mayor por defecto,
    y nosotros queremos el valor MÁS ALTO primero (orden descendente).
    """
    return sorted(
        lista_equipos,
        key=lambda eq: (-eq.puntos, -eq.diferencia_goles, -eq.goles_a_favor)
    )

def obtener_ocho_mejores_terceros(todos_los_equipos: list) -> list:
    """
    Extrae y clasifica los 8 mejores terceros de entre los 12 grupos (A al L).
    Criterios de desempate (Art. 13 simplificado del TP):
    1. Mayor cantidad de puntos.
    2. Mejor diferencia de goles.
    3. Mayor cantidad de goles marcados.
    4. Mayor prefijo telefónico del país.
    """
    # 1. Agrupar los equipos por su grupo original
    grupos = {}
    for eq in todos_los_equipos:
        if eq.grupo not in grupos:
            grupos[eq.grupo] = []
        grupos[eq.grupo].append(eq)
    
    # 2. Identificar quién quedó en 3ra posición en cada grupo
    lista_terceros = []
    for letra_grupo, miembros in grupos.items():
        tabla_ordenada = ordenar_tabla_posiciones(miembros)
        if len(tabla_ordenada) >= 3:
            # El índice 2 representa el tercer lugar de la tabla
            lista_terceros.append(tabla_ordenada[2])
            
    # 3. Ordenar la lista de terceros aplicando el 4to criterio (Prefijo telefónico)
    # Nota: El prefijo telefónico también se multiplica por -1 porque se busca el MAYOR.
    terceros_ordenados = sorted(
        lista_terceros,
        key=lambda eq: (
            -eq.puntos, 
            -eq.diferencia_goles, 
            -eq.goles_a_favor, 
            -eq.prefijo_telefonico
        )
    )
    
    # 4. Tomar los 8 mejores
    ocho_mejores = terceros_ordenados[:8]
    
    # 5. El pliego pide: "ordenados de acuerdo con el grupo al que pertenecieron (A, B... L)"
    ocho_mejores_por_grupo = sorted(ocho_mejores, key=lambda eq: eq.grupo)
    
    return ocho_mejores_por_grupo