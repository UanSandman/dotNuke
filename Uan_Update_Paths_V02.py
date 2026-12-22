import nuke

def update_node_paths():
    # Define new base paths

    ANAKARENINA = "/Users/juan/Documents/Uan_Shared/Caracol/03_TO_GRAFICAS"
    El_Gringo = "/Users/juan/Documents/Uan_Shared/Atom/El_Gringo"
    
    root_path = print nuke.root()['name'].value()
    new_route = ""

    if "ANAKARENINA" in root_path:
        new_route = ANAKARENINA
    elif "El_Gringo" in root_path:
        new_route = El_Gringo

    if "Atom" in root_path:

        # Process Read nodes
        for node in nuke.allNodes('Read'):
            file_path = node['file'].value()
            if "/01_Footage/" in file_path:
                parts = file_path.split("/01_Footage/")
                new_path = f"{new_route}/01_Footage/{parts[1]}"
                node['file'].setValue(new_path)

    else:
        # Process Read nodes
        for node in nuke.allNodes('Read'):
            file_path = node['file'].value()
            if "/03 TO_GRAFICAS/" in file_path:
                parts = file_path.split("/03_TO_GRAFICAS/")
                new_path = f"{new_route}/03_TO_GRAFICAS/{parts[1]}"
                node['file'].setValue(new_path)


    # Process Write nodes
    for node in nuke.allNodes('Write'):
        file_path = node['file'].value()
        if "/03_Render/" in file_path:
            parts = file_path.split("/03_Render/")
            new_path = f"{new_route}/03_Render/{parts[1]}"
            node['file'].setValue(new_path)

    print("Paths updated successfully!")

# Run the function
# update_node_paths()
