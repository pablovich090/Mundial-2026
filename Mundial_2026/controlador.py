# controlador.py
"""
Módulo Controlador - TP Algoritmos y Estructuras de Datos II (FP-UNA)
Actúa como el puente que conecta la lógica/persistencia con la interfaz gráfica.
Gestiona el flujo de las opciones y aplica las validaciones del negocio.
"""
from tkinter import messagebox
import persistencia
import algoritmos

class ControladorMundial:
    def __init__(self):
        # Al arrancar, el Integrante 1 recupera el estado previo del torneo
        self.torneo = persistencia.cargar_torneo()
        self.vista = None

    def set_vista(self, vista):
        """Asigna la ventana principal al controlador."""
        self.vista = vista
        # Si la configuración ya estaba cerrada en el JSON, deshabilitar edición
        if self.torneo.configuracion_cerrada:
            self.bloquear_interfaz_configuracion()

    def cerrar_configuracion_torneo(self):
        """
        Transiciona el sistema de la Opción 1 (Configuración) a la Opción 2 (Resultados).
        Valida que existan datos cargados antes de cerrar.
        """
        if not self.torneo.equipos or not self.torneo.partidos:
            messagebox.showwarning(
                "Validación de Configuración", 
                "No se puede cerrar la configuración sin haber registrado equipos y partidos primero."
            )
            return
            
        respuesta = messagebox.askyesno(
            "Confirmar Cierre", 
            "¿Está seguro de cerrar la configuración? Una vez hecho, no podrá modificar ni agregar más equipos o el fixture."
        )
        if respuesta:
            self.torneo.cerrar_configuracion()
            persistencia.guardar_torneo(self.torneo)
            self.bloquear_interfaz_configuracion()
            messagebox.showinfo("Éxito", "Configuración cerrada de forma definitiva. Ya puede registrar resultados.")

    def bloquear_interfaz_configuracion(self):
        """Modifica la vista para impedir violaciones a las reglas del pliego."""
        # Lógica para que el Integrante 3 deshabilite botones de añadir/modificar en vistas.py
        pass

    def procesar_registro_resultado(self, id_partido: int, goles1: int, goles2: int, pen1: int = 0, pen2: int = 0):
        """
        Registra el score de un partido y actualiza automáticamente las estadísticas 
        de los equipos involucrados (Fase de grupos o eliminación directa).
        """
        # Validación estricta a cargo del Integrante 4
        if not self.torneo.configuracion_cerrada:
            messagebox.showerror("Error de Flujo", "Debe cerrar la configuración del torneo antes de registrar resultados.")
            return

        partido = self.torneo.partidos.get(id_partido)
        if not partido:
            messagebox.showerror("Error", "El código del partido especificado no existe.")
            return

        # Registrar el resultado en el modelo
        partido.registrar_resultado(goles1, goles2, pen1, pen2)
        
        # Si el partido pertenece a la Fase de Grupos, actualizar tablas
        if "Grupo" in partido.fase:
            eq1 = self.torneo.equipos[partido.id_equipo1]
            eq2 = self.torneo.equipos[partido.id_equipo2]
            eq1.actualizar_estadisticas(goles1, goles2)
            eq2.actualizar_estadisticas(goles2, goles1)

        # Guardar cambios inmediatamente en el disco de forma segura
        persistencia.guardar_torneo(self.torneo)
        messagebox.showinfo("Éxito", f"Resultado del partido {id_partido} guardado correctamente.")

    def confirmar_salida(self):
        """Gestiona la Opción 4 del pliego garantizando el resguardo de datos."""
        txt_alerta = "¿Desea cerrar la aplicación? Se guardarán todos los progresos actuales."
        if messagebox.askyesno("Salir del Sistema", txt_alerta):
            # Guardado preventivo final antes de destruir procesos
            persistencia.guardar_torneo(self.torneo)
            self.vista.destroy()