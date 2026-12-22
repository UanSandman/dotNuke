
import nuke

# Esta función se llama desde menu.py para registrar el callback
def Uan_Set_To_RefF():
    
    # Esta función se ejecutará automáticamente al crear un CornerPin2D
    def on_create_cornerpin():
        node = nuke.thisNode()

        # Verificamos que el nodo sea un CornerPin2D
        if node.Class() != "CornerPin2D":
            return

        # Si el botón ya existe, no lo volvemos a agregar
        if "set_ref_frame" in node.knobs():
            return

        # Obtenemos el frame actual
        current_frame = nuke.frame()

        # Creamos el botón con el nombre que incluye el frame actual
        button_label = f"Set_Ref_F:{current_frame}"
        button_knob = nuke.PyScript_Knob("set_ref_frame", button_label)

        # Agregamos el botón al nodo y lo colocamos al inicio visualmente
        node.addKnob(button_knob)
        node.knob("set_ref_frame").setFlag(nuke.STARTLINE)

        # Función que se ejecuta al presionar el botón
        def cornerpin_tool():
            this_node = nuke.thisNode()
            current_frame = nuke.frame()

            # Actualizamos el label del botón con el frame actual
            this_node['set_ref_frame'].setLabel(f"Set_Ref_F:{current_frame}")

            # Verificamos si hay animación en los TO
            animated = any([
                this_node['to1'].isAnimated(),
                this_node['to2'].isAnimated(),
                this_node['to3'].isAnimated(),
                this_node['to4'].isAnimated()
            ])

            if animated:
                # Desactivamos los enables
                for i in range(1, 5):
                    this_node[f'enable{i}'].setValue(False)

                # Ejecutamos "copy to"
                this_node['copy_to'].execute()

                # Quitamos animaciones en los TO
                for i in range(1, 5):
                    this_node[f'to{i}'].clearAnimated()

                # Volvemos a activar los enables
                for i in range(1, 5):
                    this_node[f'enable{i}'].setValue(True)

                # Quitamos el borde negro
                this_node['black_outside'].setValue(False)
            else:
                # Si no había animación, simplemente copiamos from
                this_node['copy_from'].execute()

        # Registramos la función como global en TCL para que funcione en el botón
        nuke.tcl("python", f"cornerpin_tool = {cornerpin_tool.__name__}")
        node['set_ref_frame'].setValue("cornerpin_tool()")

    # Registramos el callback para cada nuevo CornerPin2D
    nuke.addOnCreate(on_create_cornerpin, nodeClass="CornerPin2D")
