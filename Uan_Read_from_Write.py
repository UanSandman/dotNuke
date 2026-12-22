import nuke
import os

def uan_read_from_write():
    selected_nodes = nuke.selectedNodes()
    
    if not selected_nodes:
        nuke.message("Please select a Write node.")
        return

    write_node = selected_nodes[0]
    
    if write_node.Class() != "Write":
        nuke.message("Selected node is not a Write node.")
        return

    file_path = write_node['file'].evaluate()
    
    if not os.path.exists(file_path):
        nuke.message("Not existing route, please render first!")
        return

    #if file path ends with ".exr" ".tiff" ".jpg" (any image sequence) etc. change [-8:-5]

    # Crear nodo Read
    read_node = nuke.createNode("Read")
    read_node['file'].setValue(file_path)

    # reload read node

    # Posicionar el Read node 100 píxeles debajo
    x, y = write_node.xpos(), write_node.ypos()
    read_node.setXYpos(x, y + 100)

    # Configurar el rango de fotogramas
    try:
        first = int(nuke.root()['first_frame'].value())
        last = int(nuke.root()['last_frame'].value())
        read_node['first'].setValue(first)
        read_node['last'].setValue(last)
    except:
        pass

#uan_read_from_write()
