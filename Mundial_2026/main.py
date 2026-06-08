# main.py
"""
Script Principal - TP Algoritmos y Estructuras de Datos II (FP-UNA)
Punto de acceso para la ejecución del sistema de Control del Torneo Mundial 2026.
"""
from controlador import ControladorMundial
from vistas import VentanaPrincipal

def main():
    # 1. Inicializar el controlador del torneo (Carga datos en memoria)
    contexto_controlador = ControladorMundial()
    
    # 2. Inicializar la interfaz gráfica pasando su controlador
    app = VentanaPrincipal(contexto_controlador)
    
    # 3. Vincular de forma bidireccional la vista al controlador
    contexto_controlador.set_vista(app)
    
    # 4. Iniciar el bucle de eventos de la aplicación Tkinter
    app.mainloop()

if __name__ == "__main__":
    main()