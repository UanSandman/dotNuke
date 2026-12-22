import nuke
import os

def find_and_load_degrained_version():
    # Obtener el nodo seleccionado
    selected_nodes = nuke.selectedNodes()
    
    if len(selected_nodes) != 1 or selected_nodes[0].Class() != "Read":
        nuke.message("Por favor, seleccione un solo nodo de lectura (Read).")
        return

    read_node = selected_nodes[0]
    
    # Obtener la ruta del archivo desde el nodo de lectura
    original_file_path = read_node['file'].getValue()
    file_dir = os.path.dirname(original_file_path)
    parent_dir = os.path.dirname(file_dir)
    dir_name = os.path.basename(parent_dir)
    
    # Definir la ruta base para buscar la carpeta
    base_folder = r"D:/Atom/ATOM STUDIOS LLC Dropbox/LHG/05_Assets/01_DG/LHG_101/LHG_101_01".replace("\\", "/")
    search_folder = os.path.join(base_folder, dir_name).replace("\\", "/")
    
    # Verificar si la carpeta existe y no está vacía
    if os.path.exists(search_folder) and os.listdir(search_folder):
        # Obtener el primer archivo en la carpeta
        degrained_file_path = os.path.join(search_folder, os.listdir(search_folder)[0]).replace("\\", "/")
        
        # Crear un nuevo nodo de lectura con el archivo degrainado sin abrir su panel de propiedades
        with nuke.root().begin():
            degrained_read_node = nuke.createNode("Read", inpanel=False)
            degrained_read_node['file'].setValue(degrained_file_path)
            degrained_read_node.setXYpos(read_node.xpos() - 500, read_node.ypos())
        
        # Crear y conectar un nodo de punto (Dot node) sin abrir su panel de propiedades
        with nuke.root().begin():
            dot_node = nuke.createNode("Dot", inpanel=False)
            dot_node.setXYpos(degrained_read_node.xpos() + degrained_read_node.screenWidth() // 2 - dot_node.screenWidth() // 2, 
                              degrained_read_node.ypos() + 200)
            dot_node.setInput(0, degrained_read_node)
            dot_node.knob('label').setValue("DG")
            dot_node.knob('note_font_size').setValue(45)
        
        # Crear un nodo de fondo (Backdrop node) sin abrir su panel de propiedades y conteniendo los nodos
        with nuke.root().begin():
            backdrop = nuke.nodes.BackdropNode(xpos=degrained_read_node.xpos()-50, 
                                               ypos=degrained_read_node.ypos()-150, 
                                               bdwidth=600, 
                                               bdheight=400, 
                                               tile_color=0x9AD5A6FF)  # Verde menta
            backdrop.knob('label').setValue("DG")
            backdrop.knob('note_font_size').setValue(45)
            backdrop.knob('note_font').setValue("border")
            backdrop.knob('bdwidth').setValue(10)
            
            # Ajustar la posición y tamaño del Backdrop para contener los nodos
            nodes_to_include = [degrained_read_node, dot_node]
            backdrop_min_x = min(node.xpos() for node in nodes_to_include) - 50
            backdrop_min_y = min(node.ypos() for node in nodes_to_include) - 50
            backdrop_max_x = max(node.xpos() + node.screenWidth() for node in nodes_to_include) + 50
            backdrop_max_y = max(node.ypos() + node.screenHeight() for node in nodes_to_include) + 50

            backdrop['bdwidth'].setValue(backdrop_max_x - backdrop_min_x)
            backdrop['bdheight'].setValue(backdrop_max_y - backdrop_min_y)
            backdrop.setXYpos(backdrop_min_x, backdrop_min_y)
    else:
        nuke.message(f"La carpeta {search_folder} no existe o está vacía.")
