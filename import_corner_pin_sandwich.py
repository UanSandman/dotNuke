import nuke

def create_corner_pin_sandwich():
    # Get user input for the reference frame
    reference_frame = nuke.getInput("Enter the reference frame:", "1001")
    if not reference_frame:
        nuke.message("No reference frame provided.")
        return
    
    # Create nodes
    crop1 = nuke.createNode('Crop')
    cornerpin = nuke.createNode('CornerPin2D')
    cornerpin['invert'].setValue(True)  # Stabilize
    
    paint = nuke.createNode('RotoPaint')
    
    crop2 = nuke.createNode('Crop')
    
    cornerpin2 = nuke.createNode('CornerPin2D')
    cornerpin2['invert'].setValue(False)  # Revert stabilization
    
    crop3 = nuke.createNode('Crop')
    
    # Create a backdrop node
    backdrop = nuke.createNode('BackdropNode')
    backdrop['label'].setValue(f"Reference Frame: {reference_frame}")
    backdrop['tile_color'].setValue(0x93ccff)  # Light blue
    
    # Enclose nodes in the backdrop
    nodes = [crop1, cornerpin, paint, crop2, cornerpin2, crop3]
    min_x = min(node['xpos'].value() for node in nodes)
    min_y = min(node['ypos'].value() for node in nodes)
    max_x = max(node['xpos'].value() + node.screenWidth() for node in nodes)
    max_y = max(node['ypos'].value() + node.screenHeight() for node in nodes)
    
    backdrop['bdwidth'].setValue(max_x - min_x + 100)
    backdrop['bdheight'].setValue(max_y - min_y + 100)
    backdrop['xpos'].setValue(min_x - 50)
    backdrop['ypos'].setValue(min_y - 50)
