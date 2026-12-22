import nuke

def update_node_paths():
    # Define new base paths
    new_route = "/Users/juan/Documents/Uan_Shared/Atom/El_Gringo"
    
    # Process Read nodes
    for node in nuke.allNodes('Read'):
        file_path = node['file'].value()
        if "/01_Footage/" in file_path:
            parts = file_path.split("/01_Footage/")
            new_path = f"{new_route}/01_Footage/{parts[1]}"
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
