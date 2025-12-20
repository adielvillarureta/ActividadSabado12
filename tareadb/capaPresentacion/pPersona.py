from capaLogica.lPersona import LPersona
import streamlit as st
import pandas as pd  # Necesario para crear la tabla


class PPersona:
    def __init__(self):
        self.lPersona = LPersona()
        self.construirInterfaz()

    def construirInterfaz(self):
        st.title('Bienvenidos')
        
        with st.form('formulario de registro'):
            
            txtidentificacion = st.number_input('id', min_value=0, step=1)
            txttipo = st.text_input('tipo')
            txtNombre = st.text_input('nombre')
            txtDireccion = st.text_input('direccion')
            txttelefono = st.number_input('Numerodetelefono', min_value=0, step=1)
            txtcorreo = st.text_input('correo')
            
            txtfecha_regitro = st.date_input('Fecha de Registro')
            txtestado = st.text_input('estado')

            btnGuardar = st.form_submit_button('guardar', type='primary')

            if btnGuardar:
                # Validación básica para evitar IDs vacíos o duplicados (opcional)
                if txtidentificacion == 0 or txtNombre == "":
                    st.error("El ID y el nombre son obligatorios.")
                else:
                    cliente = {
                        'id': int(txtidentificacion),
                        'nombres': txtNombre,
                        'direccion': txtDireccion,
                        'num. telefono': txttelefono,
                        'tipos': txttipo,
                        'correo': txtcorreo,
                        'fecha registro': str(txtfecha_regitro), 
                        'estado': txtestado,
                    }
                    
                    self.insertarPersona(cliente)
                    st.success('Persona guardada exitosamente')
                    st.rerun()  # Refresca la página para mostrar la tabla actualizada

        # Llamamos a mostrar la tabla después del formulario
        self.mostrarPersonas()

    def mostrarPersonas(self):
        listaPersonas = self.lPersona.mostrarPersona()
        
        if listaPersonas:
            # Convertimos la lista de diccionarios a un DataFrame de pandas
            df = pd.DataFrame(listaPersonas)
            
            # Ordenamos las columnas como quieras que se muestren
            columnas_orden = ['id', 'tipos', 'nombres', 'direccion', 
                              'num. telefono', 'correo', 'fecha registro', 'estado']
            df = df[columnas_orden]
            
            st.subheader("Personas Registradas")
            st.dataframe(df, use_container_width=True)  # Tabla interactiva y bonita
        else:
            st.info("No hay personas registradas.")

    def insertarPersona(self, cliente: dict):
        self.lPersona.insertarPersona(cliente)
