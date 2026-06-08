# modelos.py
"""
Módulo de Modelos de Datos - TP Algoritmos y Estructuras de Datos II (FP-UNA)
Este archivo define las entidades principales del torneo utilizando POO nativa.
"""

class Torneo:
    def __init__(self, nombre: str, fecha_inicio: str, fecha_fin: str):
        self.nombre = nombre [cite: 27]
        self.fecha_inicio = fecha_inicio [cite: 28]
        self.fecha_fin = fecha_fin [cite: 29]
        self.configuracion_cerrada = False  # Controla la transición de Opción 1 a Opción 2 [cite: 56, 57]
        
        # Estructuras de datos eficientes para almacenamiento en memoria 
        self.equipos = {}  # Hash Map (dict): id_equipo -> Objeto Equipo [cite: 31]
        self.partidos = {} # Hash Map (dict): id_partido -> Objeto Partido [cite: 37]
        self.grupos = {}   # Hash Map (dict): letra_grupo -> Lista de objetos Equipo [cite: 36]

    def cerrar_configuracion(self):
        """Bloquea las modificaciones futuras del fixture y equipos[cite: 56]."""
        self.configuracion_cerrada = True


class Equipo:
    def __init__(self, id_equipo: str, pais: str, abreviatura: str, prefijo_telefonico: int, grupo: str):
        self.id_equipo = id_equipo         # Ej: "A1", "A2" [cite: 31]
        self.pais = pais                   # Ej: "Paraguay" [cite: 32]
        self.abreviatura = abreviatura     # Ej: "PAR" [cite: 33]
        self.prefijo_telefonico = prefijo_telefonico  # Ej: 595 (Clave para desempate de terceros) [cite: 34, 71]
        self.grupo = grupo                 # Ej: "A", "B"... [cite: 36]
        
        # Atributos dinámicos para la tabla de posiciones (Fase de Grupos) [cite: 14, 66]
        self.partidos_jugados = 0
        self.partidos_ganados = 0
        self.partidos_empatados = 0
        self.partidos_perdidos = 0
        self.goles_a_favor = 0
        self.goles_en_contra = 0
        self.diferencia_goles = 0
        self.puntos = 0
        
        # Historial de avance en el torneo (Para el informe de máximo avance alcanzado) [cite: 74]
        self.maximo_avance = "Fase de Grupos"  # Valor por defecto inicial [cite: 74]

    def actualizar_estadisticas(self, goles_favor: int, goles_contra: int):
        """Calcula de forma acumulativa el rendimiento en la fase de grupos[cite: 66]."""
        self.partidos_jugados += 1
        self.goles_a_favor += goles_favor
        self.goles_en_contra += goles_contra
        self.diferencia_goles = self.goles_a_favor - self.goles_en_contra
        
        if goles_favor > goles_contra:
            self.partidos_ganados += 1
            self.puntos += 3
        elif goles_favor == goles_contra:
            self.partidos_empatados += 1
            self.puntos += 1
        else:
            self.partidos_perdidos += 1


class Partido:
    def __init__(self, id_partido: int, fecha: str, hora: str, lugar: str, 
                id_equipo1: str, id_equipo2: str, fase: str):
        self.id_partido = id_partido
        self.fecha = fecha           # Formato: "DD/MM/AAAA" [cite: 38]
        self.hora = hora             # Formato: "HH:MM" [cite: 39]
        self.lugar = lugar           # Estadio / Siete [cite: 40]
        self.id_equipo1 = id_equipo1 [cite: 41]
        self.id_equipo2 = id_equipo2 [cite: 42]
        self.fase = fase             # Ej: "Grupo A", "Dieciseisavos", "Semifinal"... [cite: 74]
        
        # Resultados (Se inicializan en None o 0 hasta el Registro de Resultados) [cite: 13, 57]
        self.goles_equipo1 = None [cite: 43]
        self.goles_equipo2 = None [cite: 44]
        self.penales_equipo1 = 0   # Solo para eliminación directa si hay empate [cite: 45, 73]
        self.penales_equipo2 = 0 [cite: 46]
        self.jugado = False        # Bandera para saber si el resultado ya fue cargado

    def registrar_resultado(self, goles1: int, goles2: int, pen1: int = 0, pen2: int = 0):
        """Asigna el score final del encuentro[cite: 13, 57]."""
        self.goles_equipo1 = goles1 [cite: 43]
        self.goles_equipo2 = goles2 [cite: 44]
        self.penales_equipo1 = pen1 [cite: 45]
        self.penales_equipo2 = pen2 [cite: 46]
        self.jugado = True