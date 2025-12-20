from capaLogica.lPersona import LPersona
import streamlit as st


class PPersona:
    def __init__(self):
        self.lPersona = LPersona()
        self.construirInterfaz()

    def construirInterfaz(self):
        st.title('Bienvenidos')
        with st.form('formulario de registro'):
            
            txtidentificacion = st.number_input('id')
            txttipo = st.text_input('tipo')
            txtNombre = st.text_input('nombre')
            txtDireccion = st.text_input('direccion')
            txttelefono = st.number_input('Numerodetelefono')
            txtcorreo = st.text_input('correo')
            
            txtfecha_regitro = st.date_input('Fecha de Registro')
            txtestado = st.text_input('estado')

           
            btnGuardar = st.form_submit_button('guardar', type='primary')

            if btnGuardar:
              
                cliente = {
                    'id': txtidentificacion,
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

        self.mostrarPersonas()

    def mostrarPersonas(self):
       
        listaPersonas = self.lPersona.mostrarPersona()
        if listaPersonas: 
            pass
            
        else:
            st.write("No hay personas registradas.")

    def insertarPersona(self, cliente: dict):
       
        self.lPersona.insertarPersona(cliente)
