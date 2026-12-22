import os
import nuke

# Listas de rutas rápidas para selección rápida
rutas_antiguas = [
    'Z:/',
    '/Users/juan/Documents/Uan_Shared/Caracol/',
    'Y:/'
]

rutas_nuevas = [
    '/Users/juan/Documents/Uan_Shared/Caracol/',
    'Z:/',
    'Y:/'
]

# Función para mostrar un menú desplegable de rutas en Nuke
def mostrar_menu_desplegable(opciones, mensaje):
    """
    Muestra un menú desplegable en Nuke y devuelve la opción seleccionada.
    
    Parámetros:
    opciones (list): Lista de opciones para mostrar.
    mensaje (str): Mensaje que se mostrará en el diálogo.
    
    Retorna:
    str: La opción seleccionada por el usuario.
    """
    panel = nuke.Panel(mensaje)
    panel.addEnumerationPulldown("Selecciona una opción:", " ".join(opciones + ["Ingresar manualmente"]))
    
    if panel.show():
        seleccion = panel.value("Selecciona una opción:")
        if seleccion == "Ingresar manualmente":
            return nuke.getInput("Ingresa la ruta manualmente:")
        else:
            return seleccion
    return None

# Función para cambiar la raíz de las rutas de los nodos Read y Write
def cambiar_raiz_rutas(ruta_original, nueva_raiz):
    def regla_simple(ruta, ruta_original):
        return ruta.startswith(ruta_original)
    
    for nodo in nuke.allNodes():
        if nodo.Class() in ['Read', 'Write']:
            file_knob = nodo.knob('file')
            if file_knob:
                ruta_actual = file_knob.value()
                if regla_simple(ruta_actual, ruta_original):
                    nueva_ruta = ruta_actual.replace(ruta_original, nueva_raiz, 1)
                    file_knob.setValue(nueva_ruta)
                    print(f"Ruta actualizada en {nodo.name()}: {nueva_ruta}")

# Función principal para ejecutar el script
def ejecutar_script():
    ruta_antigua = mostrar_menu_desplegable(rutas_antiguas, "Selecciona la raíz antigua")
    if not ruta_antigua:
        return

    nueva_raiz = mostrar_menu_desplegable(rutas_nuevas, "Selecciona la nueva raíz")
    if nueva_raiz:
        cambiar_raiz_rutas(ruta_antigua, nueva_raiz)

# Integración en el menú de Nuke
custom_menu = nuke.menu('Nuke').addMenu('Scripts Personalizados')
custom_menu.addCommand('Cambiar Rutas', 'cambiar_rutas.ejecutar_script()')


