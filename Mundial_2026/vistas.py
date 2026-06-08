# vistas.py
"""
Módulo de Interfaz Gráfica (Vista) - TP Algoritmos y Estructuras de Datos II (FP-UNA)
Construye la ventana principal con Tkinter, la zona de títulos dinámica y las pestañas de navegación.
"""
import tkinter as tk
from tkinter import ttk, messagebox
import time

class VentanaPrincipal(tk.Tk):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador
        
        # Configuración básica de la ventana
        self.title("FIFA Copa Mundial 2026 - FP-UNA")
        self.geometry("1024x680")
        self.minimum_size = (800, 600)
        
        # 1. ZONA DE TÍTULOS OBLIGATORIA (Superior)
        self.crear_zona_titulos()
        
        # 2. CONTENEDOR PRINCIPAL DE OPCIONES (Menú de Pestañas)
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Crear las diferentes pantallas (Frames independientes)
        self.frame_configuracion = ttk.Frame(self.notebook)
        self.frame_resultados = ttk.Frame(self.notebook)
        self.frame_informes = ttk.Frame(self.notebook)
        
        # Añadir las pestañas al menú principal según el pliego
        self.notebook.add(self.frame_configuracion, text="1. Configuración del Torneo")
        self.notebook.add(self.frame_resultados, text="2. Registro de Resultados")
        self.notebook.add(self.frame_informes, text="3. Emisión de Informes")
        
        # Construir el contenido interno visual de cada pestaña
        self.construir_pestaña_configuracion()
        self.construir_pestaña_resultados()
        self.construir_pestaña_informes()
        
        # Botón de Salida (Opción 4 del pliego) en la barra inferior
        self.crear_barra_inferior()

    def crear_zona_titulos(self):
        """Construye el encabezado obligatorio con reloj en tiempo real."""
        # Contenedor con borde y color contrastante
        frame_header = tk.Frame(self, bg="#1a365d", bd=2, relief="groove")
        frame_header.pack(fill="x", side="top", ipady=5)
        
        # Texto de la Universidad / Asignatura (Izquierda)
        lbl_asignatura = tk.Label(
            frame_header, 
            text="Algoritmos y Estructuras de Datos II | FP-UNA", 
            fg="white", bg="#1a365d", font=("Arial", 10, "bold")
        )
        lbl_asignatura.pack(side="left", padx=15)
        
        # Nombre de la Aplicación (Centro)
        lbl_app = tk.Label(
            frame_header, 
            text="CONTROL DE TORNEO DEPORTIVO", 
            fg="#fbd38d", bg="#1a365d", font=("Arial", 14, "bold")
        )
        lbl_app.pack(side="left", expand=True)
        
        # Reloj Dinámico: Fecha y Hora Actuales (Derecha)
        self.lbl_reloj = tk.Label(
            frame_header, 
            text="", 
            fg="white", bg="#1a365d", font=("Arial", 10, "italic")
        )
        self.lbl_reloj.pack(side="right", padx=15)
        
        # Iniciar la actualización constante del tiempo
        self.actualizar_reloj()

    def actualizar_reloj(self):
        """Actualiza el texto del reloj de forma recursiva cada segundo."""
        tiempo_actual = time.strftime("%d/%m/%Y %H:%M:%S")
        self.lbl_reloj.config(text=f"Fecha/Hora: {tiempo_actual}")
        self.after(1000, self.actualizar_reloj)

    def construir_pestaña_configuracion(self):
        """Elementos para ingresar Torneo, Grupos, Equipos y Fixture."""
        lbl = ttk.Label(self.frame_configuracion, text="Registro de Equipos y Calendario de Partidos", font=("Arial", 12, "bold"))
        lbl.pack(pady=10)
        
        # Aquí van los formularios de texto, botones para agregar equipos, etc.
        # Al terminar, un botón llamará a controlador.cerrar_configuracion()

    def construir_pestaña_resultados(self):
        """Interfaz para la carga manual de puntajes una vez cerrado el fixture."""
        lbl = ttk.Label(self.frame_resultados, text="Ingreso de Scores de Partidos Disputados", font=("Arial", 12, "bold"))
        lbl.pack(pady=10)
        
        # Aquí irá una lista de partidos pendientes para seleccionar e ingresar goles.

    def construir_pestaña_informes(self):
        """Submenú gráfico para la selección de los 5 informes requeridos."""
        lbl = ttk.Label(self.frame_informes, text="Submenú de Reportes del Sistema", font=("Arial", 12, "bold"))
        lbl.pack(pady=10)
        
        # Botones radiales o un combobox para elegir el reporte que se mostrará en un Treeview.

    def crear_barra_inferior(self):
        """Barra inferior que aloja el botón obligatorio de Salir (Opción 4)."""
        frame_footer = ttk.Frame(self)
        frame_footer.pack(fill="x", side="bottom", padx=10, pady=5)
        
        btn_salir = ttk.Button(frame_footer, text="4. Salir de la Aplicación", command=self.controlador.confirmar_salida)
        btn_salir.pack(side="right")