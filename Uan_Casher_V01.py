import nuke
import os
import threading

def normalize_path(path):
    return path.replace('\\', '/')

def create_checkpoint():
    script_path = nuke.root().name()

    if not script_path or '/02_Comp/' not in script_path:
        nuke.message("Invalid route /02_Comp/ file is required")
        return

    panel = nuke.Panel("Create Checkpoint")
    suffixVariable = {
        'CHECK': '#d35400',   # Checkpoint
        'DEGRAIN': '#f5b041', # Degrain
        'CLEAN': '#5499c7',   # Clean
        'UTL': '#7d3c98',     # Utility (32-bit passes)
        'CAT': '#e74c3c',     # CopyCat training files
        'CRYPTO': '#8e44ad',  # Cryptomatte (32-bit)
        'MATTE': '#5ae934',   # Rendered masks
        'MOV': '#48c9b0'      # Apple ProRes previews
    }

    panel.addEnumerationPulldown("Suffix", " ".join(suffixVariable.keys()))
    panel.addSingleLineInput("Render Name", "")
    # panel.addButton("Render")  # Adding the button to the panel.... Work in progress

    if not panel.show():
        return

    suffix = panel.value("Suffix")
    render_name = panel.value("Render Name").strip()


    base_path = normalize_path(script_path.replace('/02_Comp/', '/05_PreRender/'))
    output_dir = normalize_path(os.path.join(os.path.dirname(base_path), f"{suffix}_{render_name}"))

    os.makedirs(output_dir, exist_ok=True)

    output_path = normalize_path(f"{output_dir}/{suffix}_{render_name}.%04d.exr")

    tile_color_hex = int(suffixVariable[suffix][1:] + 'FF', 16)

    selected_nodes = nuke.selectedNodes()
    last_selected_node = selected_nodes[-1] if selected_nodes else None

    # Render settings
    if suffix in ["UTL", "CRYPTO"]:
        write_node = nuke.nodes.Write(
            channels="all",
            file_type="exr",
            datatype="32 bit float",
            raw=True,
            file=output_path,
            create_directories=True,
            tile_color=tile_color_hex
        )
    elif suffix == "MOV":
        mov_output_path = output_path[:-8] + '.mov'
        write_node = nuke.nodes.Write(
            channels="all",
            file_type="mov",
            file=mov_output_path,
            colorspace="matte_paint",
            create_directories=True,
            tile_color=tile_color_hex
        )
    else:
        write_node = nuke.nodes.Write(
            channels="all",
            file_type="exr",
            raw=True,
            file=output_path,
            create_directories=True,
            tile_color=tile_color_hex
        )

    write_node.setName(f"Checkpoint_{render_name}")

    # # If the user clicks "Render", execute the render.......Work in progress
    # if panel.value("Render Now"):
    #     render_node(write_node)

    if last_selected_node:
        write_node.setXYpos(last_selected_node.xpos(), last_selected_node.ypos() + 100)
        write_node.setInput(0, last_selected_node)

    # Set afterRender
    write_node['afterRender'].setValue(f"import threading; threading.Timer(0.2, nuke.executeInMainThread, (create_read_node, '{write_node.name()}')).start()")              #threading.Timer 

    nuke.message(f"Checkpoint created succesfully")

def create_read_node(write_node_name):
    write_node = nuke.toNode(write_node_name)
    if not write_node:
        return

    file_path = normalize_path(write_node['file'].value())
    first_frame = int(nuke.root().firstFrame())
    last_frame = int(nuke.root().lastFrame())

    first_frame_rendered = file_path.replace("%04d", f"{first_frame:04d}")

    if not os.path.exists(first_frame_rendered):
        nuke.warning(f"File not found: {first_frame_rendered}.")

    read_node = nuke.createNode("Read", inpanel=False)
    read_node['file'].setValue(file_path)
    read_node['first'].setValue(first_frame)
    read_node['last'].setValue(last_frame)
    read_node['origfirst'].setValue(first_frame)
    read_node['origlast'].setValue(last_frame)
    read_node.knob('reload').execute()

    read_node.setXYpos(write_node.xpos(), write_node.ypos() + 120)
    write_node['disable'].setValue(True)

create_checkpoint()
