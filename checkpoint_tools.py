import nuke
import os
import __main__

def normalize_path(path):
    """Normalize file paths to use forward slashes."""
    return path.replace("\\", "/")

def create_write_checkpoint():
    # Check if the root script is valid
    script_path = nuke.root().name()
    if not script_path or script_path == "Root":
        nuke.message("Please save your project before creating a checkpoint.")
        return

    if '/02_Comp/' not in script_path:
        nuke.message("Invalid script path. '/02_Comp/' is required.")
        return

    # Construct output path
    output_base_path = normalize_path(script_path.replace('/02_Comp/', '/05_PreRender/'))
    suffixes_colors = {
        'DGN': (0.5, 0.5, 0.5), 'CAT': (1, 0, 0), 'BG': (0, 0, 1),
        'KEY': (0.5, 0, 0.5), 'CLEAN': (0, 0.5, 1), 'PR': (0, 0.5, 1),
        'CG': (0.8, 0.5, 0), 'FX': (0.5, 0.5, 0.5), 'VCT': (1, 0.5, 1),
        'ALPH': (0, 0, 0.5), 'ST': (0.5, 0.5, 0), 'UTL': (0.2, 0.6, 0.8),
        'KRPT': (0.3, 0.3, 0.3)
    }

    # Display UI for suffix and render name
    panel = nuke.Panel("Create Checkpoint")
    panel.addEnumerationPulldown("Suffix", " ".join(suffixes_colors.keys()))
    panel.addSingleLineInput("Render Name", "_")
    if not panel.show():
        return

    suffix = panel.value("Suffix")
    render_name = panel.value("Render Name").strip()
    if not render_name:
        nuke.message("Render name is required.")
        return

    # Generate a versioned directory for the output
    version = 1
    while True:
        versioned_name = f"{suffix}_{render_name}_v{version:03d}"
        output_dir = normalize_path(os.path.join(os.path.dirname(output_base_path), versioned_name))
        try:
            os.makedirs(output_dir, exist_ok=True)
            break
        except Exception as e:
            nuke.error(f"Failed to create output directory: {str(e)}")
            return
        version += 1

    try:
        # Create and configure the Write node
        checkpoint_node = nuke.createNode('Write')
        checkpoint_node.setName(f"Checkpoint_{render_name}_v{version:03d}")
        checkpoint_node['channels'].setValue('all')
        checkpoint_node['file_type'].setValue('exr')
        checkpoint_node['raw'].setValue(True)
        checkpoint_node['create_directories'].setValue(True)

        file_path = normalize_path(os.path.join(output_dir, f"{versioned_name}.%04d.exr"))
        checkpoint_node['file'].setValue(file_path)

        # Set the tile color
        color = suffixes_colors.get(suffix, (1, 1, 1))
        tile_color = int('%02x%02x%02x%02x' % (
            int(color[0] * 255), int(color[1] * 255),
            int(color[2] * 255), 255), 16)
        checkpoint_node['tile_color'].setValue(tile_color)

        # Attach `afterRender` script to create the Read node
        checkpoint_node['afterRender'].setValue(
            "import nuke\nnuke.thisNode()['disable'].setValue(True)\nimport __main__\n__main__.create_read_node()"
        )

        nuke.message(f"Checkpoint node created successfully!\nOutput path: {file_path}")
    except Exception as e:
        nuke.error(f"Failed to create Checkpoint node: {str(e)}")

def create_read_node():
    try:
        write_node = nuke.thisNode()
        file_path = normalize_path(write_node['file'].value())

        # Verify rendered file exists
        first_frame_rendered = file_path.replace("%04d", "0001")  # First frame as "0001"
        if not os.path.exists(first_frame_rendered):
            nuke.message(f"Rendered file not found: {first_frame_rendered}. Please verify the path.")
            return

        # Create and configure Read node
        read_node = nuke.createNode("Read", inpanel=False)
        read_node['file'].setValue(file_path)
        read_node['first'].setValue(int(nuke.root().knob('first_frame').value() or 1))
        read_node['last'].setValue(int(nuke.root().knob('last_frame').value() or 100))
        read_node['colorspace'].setValue(write_node['colorspace'].value())

        # Position Read node below Write node
        read_node.setXYpos(write_node.xpos(), write_node.ypos() + 150)

        # Disable Write node
        write_node['disable'].setValue(True)

        nuke.message(f"Read node created successfully for: {file_path}")
    except Exception as e:
        nuke.error(f"Error creating Read node: {str(e)}")

# Register the create_read_node function globally
__main__.create_read_node = create_read_node
