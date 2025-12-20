import streamlit as st
import pandas as pd

class LPersona:
    def __init__(self):
        self.personas = []

    def insertarPersona(self, persona):
        self.personas.append(persona)

    def mostrarPersona(self):
        return self.personas

    def actualizarPersona(self, id_persona, nuevos_datos):
        for p in self.personas:
            if p['id'] == id_persona:
                p.update(nuevos_datos)
                return True
        return False

    def eliminarPersona(self, id_persona):
        self.personas = [p for p in self.personas if p['id'] != id_persona]

class PPersona:
    def __init__(self):
        self.lPersona = LPersona()
        self.construirInterfaz()

    def insertarPersona(self, cliente):
        self.lPersona.insertarPersona(cliente)
        st.success("Persona registrada exitosamente!")

    def construirInterfaz(self):
        st.title('Sistema de Registro de Personas')

        tab1, tab2 = st.tabs(["Registrar Persona", "Ver y Gestionar Personas"])

        with tab1:
            st.header("Registro de Nueva Persona")
            with st.form('formulario_de_registro'):
                txtidentificacion = st.number_input('ID', min_value=1, step=1, key="reg_id")
                txttipo = st.text_input('Tipo', key="reg_tipo")
                txtNombre = st.text_input('Nombre', key="reg_nombre")
                txtDireccion = st.text_input('Dirección', key="reg_dir")
                txttelefono = st.number_input('Número de Teléfono', min_value=0, step=1, key="reg_tel")
                txtcorreo = st.text_input('Correo', key="reg_correo")
                txtfecha_regitro = st.date_input('Fecha de Registro', key="reg_fecha")
                txtestado = st.text_input('Estado', key="reg_estado")

                btnGuardar = st.form_submit_button('Guardar', type='primary')

                if btnGuardar:
                    if not txtNombre or not txtidentificacion:
                        st.error("ID y Nombre son obligatorios.")
                    else:
                        cliente = {
                            'id': int(txtidentificacion),
                            'tipo': txttipo,
                            'nombres': txtNombre,
                            'direccion': txtDireccion,
                            'num. telefono': txttelefono,
                            'correo': txtcorreo,
                            'fecha registro': str(txtfecha_regitro),
                            'estado': txtestado,
                        }
                        self.insertarPersona(cliente)

        with tab2:
            st.header("Lista de Personas Registradas")
            listaPersonas = self.lPersona.mostrarPersona()

            if listaPersonas:
                df = pd.DataFrame(listaPersonas)
                columnas = ['id', 'tipo', 'nombres', 'direccion', 'num. telefono', 'correo', 'fecha registro', 'estado']
                df = df[columnas]
                st.dataframe(df, use_container_width=True)

                st.subheader("Editar o Eliminar Persona")
                ids_disponibles = [p['id'] for p in listaPersonas]
                selected_id = st.selectbox("Selecciona el ID de la persona", options=ids_disponibles)

                if selected_id:
                    persona = next(p for p in listaPersonas if p['id'] == selected_id)

                    with st.form("form_editar"):
                        new_tipo = st.text_input('Tipo', value=persona['tipo'])
                        new_nombre = st.text_input('Nombre', value=persona['nombres'])
                        new_direccion = st.text_input('Dirección', value=persona['direccion'])
                        new_telefono = st.number_input('Número de Teléfono', value=int(persona['num. telefono']) if persona['num. telefono'] else 0)
                        new_correo = st.text_input('Correo', value=persona['correo'])
                        new_fecha = st.date_input('Fecha de Registro', value=pd.to_datetime(persona['fecha registro']))
                        new_estado = st.text_input('Estado', value=persona['estado'])

                        col1, col2 = st.columns(2)
                        with col1:
                            btn_actualizar = st.form_submit_button("Actualizar")
                        with col2:
                            btn_eliminar = st.form_submit_button("Eliminar", type="secondary")

                        if btn_actualizar:
                            nuevos_datos = {
                                'tipo': new_tipo,
                                'nombres': new_nombre,
                                'direccion': new_direccion,
                                'num. telefono': new_telefono,
                                'correo': new_correo,
                                'fecha registro': str(new_fecha),
                                'estado': new_estado,
                            }
                            if self.lPersona.actualizarPersona(selected_id, nuevos_datos):
                                st.success("Persona actualizada exitosamente!")
                                st.rerun()
                            else:
                                st.error("Error al actualizar.")

                        if btn_eliminar:
                            if st.session_state.get('confirmar_eliminar') != selected_id:
                                st.session_state.confirmar_eliminar = selected_id
                                st.warning("¿Estás seguro de eliminar esta persona? Presiona nuevamente 'Eliminar' para confirmar.")
                            else:
                                self.lPersona.eliminarPersona(selected_id)
                                st.success("Persona eliminada exitosamente!")
                                if 'confirmar_eliminar' in st.session_state:
                                    del st.session_state.confirmar_eliminar
                                st.rerun()

            else:
                st.info("No hay personas registradas.")

if __name__ == "__main__":
    PPersona()
