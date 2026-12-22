
"""try:
    import Uan_Set_To_RefF
except Exception as e:
    import traceback
    nuke.message("Error en Uan_Set_To_RefF:\n\n" + traceback.format_exc())"""



import nuke

import AlignDots

nuke.menu('Nuke').addCommand('Extra/Align Dots', "AlignDots.AlignDots()", "z", shortcutContext=2)

#import 


#nuke.menu('Nuke').addCommand('Extra/Close All Properties', "CloseAllProperties.CloseAllProperties()", "shift+|") # two backslashes necessary to write one, as it is an escape character

import GoToDirectory
nuke.menu('Nuke').addCommand('Extra/Go To Directory', "GoToDirectory.GoToDirectory()", "shift+f")

import Offbranch

nuke.menu('Nuke').addCommand('Extra/Offbranch', "Offbranch.Offbranch()", "shift+g", shortcutContext=2)

import GrayAutoBackdrop
nuke.menu('Nuke').addCommand('Extra/Gray Auto Backdrop', lambda: GrayAutoBackdrop.GrayAutoBackdrop(), "alt+b", shortcutContext=2)

import nuke
nuke.pluginAddPath('icons')

toolbar = nuke.menu('Nodes')
Menu = toolbar.addMenu('1E', icon='1E.png')
Menu.addCommand('Blendspill 1E', 'nuke.createNode("Blendspill_1E")')
#Menu.addCommand('que le den IBKColour', 'nuke.createNode("j_IBKColour")')

nodesMenu = nuke.menu('Nodes')
nodesMenu.addCommand('Transform/CardToTrack/CardToTrack', 'nuke.createNode(\'CardToTrack2\')',icon='my.png')
nodesMenu.addCommand('Transform/CardToTrack/CProject', 'nuke.createNode(\'CProject2\')',icon='CornerPin.png')
nodesMenu.addCommand('Transform/CardToTrack/TProject', 'nuke.createNode(\'TProject2\')',icon='Transform.png')




####Send to Mocha####
import nuke
from mocha.send_to_mocha import SendToMocha

# Add a menu item to send the Read node to Mocha
toolbar = nuke.menu("Nuke")
mocha_menu = toolbar.addMenu("Mocha")
mocha_menu.addCommand("Send Read Node to Mocha", lambda: SendToMocha(), "Ctrl+Alt+Shift+M")


####degrained_loader####
import nuke
import degrained_loader

# Asignar el atajo de teclado
nuke.menu('Nuke').addCommand('Extra/Find and Load Degrained Version', lambda: degrained_loader.find_and_load_degrained_version(), 'ctrl+shift+D')


####Cambiar Rutas
import cambiar_rutas



### Depth anything
toolbar = nuke.menu("Nodes")
toolbar.addCommand('Cattery/Depth Estimation/DepthAnythingV2', 'nuke.createNode("DepthAnythingV2")', icon="DepthAnythingV2.png")

nuke.load("checkpoint_tools.py")

import nuke
toolbar = nuke.menu("Nodes")
toolbar.addCommand('Cattery/Optical Flow/RIFE', 'nuke.createNode("RIFE")', icon="RIFE.png")


# import checkpoint_tools
# toolbar = nuke.toolbar("Nodes")
# custom_menu = toolbar.addMenu("Custom Tools", icon="python.png")
# custom_menu.addCommand("Create Checkpoint", "checkpoint_tools.create_write_checkpoint()", "Ctrl+Shift+A")

# import Uan_Casher_V01
# toolbar = nuke.menu("Nodes")
# custom_menu = toolbar.addMenu("Uan Tools")  # Creates a custom menu
# custom_menu.addCommand("Create Checkpoint", "Uan_Casher_V01.create_checkpoint()", "Ctrl+Shift+A", icon="Write.png") 

# m.addCommand("Documentation", "openNSTDocumentation()", icon="info_icon.png", index = 00)


# import nuke
# import Uan_Casher_V01  # Only import the module, don't execute it

# Add to toolbar

import nuke
import Uan_Casher_V01  

# Add to toolbar
toolbar = nuke.menu("Nodes")
custom_menu = toolbar.addMenu("Uan Tools")  
custom_menu.addCommand("Create Checkpoint", "Uan_Casher_V01.create_checkpoint()", "Ctrl+Shift+A", icon="Write.png") 
custom_menu.addSeparator()
custom_menu.addCommand('Help', "import webbrowser; webbrowser.open('https://youtu.be/Q7kGPdjJJl8')", "ctrl+alt+h")

custom_menu.addSeparator()

import Uan_Update_Paths_V01
# Add to toolbar
toolbar = nuke.menu("Nodes")
custom_menu = toolbar.addMenu("Uan Tools")  
custom_menu.addCommand("Change Routes", "Uan_Update_Paths_V01.update_node_paths()", "Shift+R", icon="Write.png") 
custom_menu.addSeparator()
# custom_menu.addCommand('Help', "import webbrowser; webbrowser.open('https://youtu.be/Q7kGPdjJJl8')", "ctrl+alt+h")

import Uan_Read_from_Write_V01
# Add to toolbar
toolbar = nuke.menu("Nodes")
custom_menu = toolbar.addMenu("Uan Tools")  
custom_menu.addCommand("Read from Write", "Uan_Read_from_Write_V01.uan_read_from_write()", "Shift+w", icon="Read.png") 
#custom_menu.addSeparator()
# custom_menu.addCommand('Help', "import webbrowser; webbrowser.open('https://youtu.be/Q7kGPdjJJl8')", "ctrl+alt+h")

"""import Uan_Set_To_RefF
Uan_Set_To_RefF.Uan_Set_To_RefF()"""

