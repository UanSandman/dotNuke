#########################   Reemplazar rutas relativas  ############################


import nuke

# Obtener los valores de los knobs del nodo
ruta_dropbox = '/ATOM STUDIOS LLC Dropbox/'

#Crear un bucle por todos los nodos write que busque y reemplace
def replace_file_path(node, ruta_maquina_actual):
    if 'file' in node.knobs():
        file_path = node['file'].value()

        #Proceder solo si el nodo esta alojado en la carpeta dropbox compartida
        if '/ATOM STUDIOS LLC Dropbox/' in file_path:

            # Obtener la ruta de la maquina actual
            partes = file_path.split(ruta_dropbox)
            ruta_maquina_old = partes[0]
            print('ruta maquina anterior:', ruta_maquina_old)
            print('ruta maquina nueva:', ruta_maquina_actual)

            new_file_path = file_path.replace(ruta_maquina_old, ruta_maquina_actual)
            print('ruta nueva completa:', new_file_path)
            node['file'].setValue(new_file_path)

def main():
    # Obtener la ruta relativa donde esta guardado el proyecto
    ruta_relativa = nuke.script_directory()
    # Proceder solo si el script actual esta alojado en la carpeta dropbox compartida
    if ruta_dropbox in ruta_relativa:

        # Obtener la ruta de la maquina actual
        partes = ruta_relativa.split(ruta_dropbox)
        ruta_maquina_actual = partes[0]
    else:
        return

    for node in nuke.allNodes(recurseGroups=True):
        if node.Class() in ['Read', 'Write']:
            replace_file_path(node, ruta_maquina_actual)

nuke.addOnScriptLoad(main)

