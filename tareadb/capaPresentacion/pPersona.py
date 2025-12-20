import streamlit as st
import pandas as pd
from datetime import datetime
from conexion import obtener_conexion

st.set_page_config(page_title="Registro de Personas", layout="wide")

class PPersona:
    def __init__(self):
        self.construirInterfaz()

    def obtener_personas(self):
        """Obtiene todas las personas de la tabla cliente"""
        conexion = obtener_conexion()
        if conexion:
            try:
                query = """
                SELECT id, tipo, nombres, direccion, 
                       `num. telefono` as num_telefono, 
                       correo, `fecha registro` as fecha_registro, 
                       estado 
                FROM cliente
                ORDER BY id
                """
                df = pd.read_sql(query, conexion)
                return df
            except Exception as e:
                st.error(f"Error al cargar datos: {e}")
                return pd.DataFrame()
            finally:
                conexion.close()
        return pd.DataFrame()

    def insertar_persona(self, datos):
        conexion = obtener_conexion()
        if conexion:
            try:
                cursor = conexion.cursor()
                query = """
                INSERT INTO cliente 
                (id, tipo, nombres, direccion, `num. telefono`, correo, `fecha registro`, estado)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """
                valores = (
                    datos['id'], datos['tipo'], datos['nombres'], datos['direccion'],
                    datos['num_telefono'], datos['correo'], datos['fecha_registro'], datos['estado']
                )
                cursor.execute(query, valores)
                conexion.commit()
                st.success("Persona registrada exitosamente!")
            except Exception as e:
                st.error(f"Error al insertar: {e}")
            finally:
                cursor.close()
                conexion.close()

    def actualizar_persona(self, id_persona, nuevos_datos):
        conexion = obtener_conexion()
        if conexion:
            try:
                cursor = conexion.cursor()
                query = """
                UPDATE cliente SET 
                tipo=%s, nombres=%s, direccion=%s, `num. telefono`=%s,
                correo=%s, `fecha registro`=%s, estado=%s
                WHERE id=%s
                """
                valores = (
                    nuevos_datos['tipo'], nuevos_datos['nombres'], nuevos_datos['direccion'],
                    nuevos_datos['num_telefono'], nuevos_datos['correo'],
                    nuevos_datos['fecha_registro'], nuevos_datos['estado'], id_persona
                )
                cursor.execute(query, valores)
                conexion.commit()
                if cursor.rowcount > 0:
                    st.success("Persona actualizada exitosamente!")
                    return True
                else:
                    st.error("No se encontró la persona.")
                    return False
            except Exception as e:
                st.error(f"Error al actualizar: {e}")
                return False
            finally:
                cursor.close()
                conexion.close()
        return False

    def eliminar_persona(self, id_persona):
        conexion = obtener_conexion()
        if conexion:
            try:
                cursor = conexion.cursor()
                query = "DELETE FROM cliente WHERE id = %s"
                cursor.execute(query, (id_persona,))
                conexion.commit()
                if cursor.rowcount > 0:
                    st.success("Persona eliminada exitosamente!")
                else:
                    st.error("No se encontró la persona a eliminar.")
            except Exception as e:
                st.error(f"Error al eliminar: {e}")
            finally:
                cursor.close()
                conexion.close()

    def construirInterfaz(self):
        st.title('🧑 Sistema de Registro de Personas')

        tab1, tab2 = st.tabs(["Registrar Nueva Persona", "Ver y Gestionar Personas"])

        with tab1:
            st.header("Registro de Nueva Persona")
            with st.form('formulario_de_registro'):
                col1, col2 = st.columns(2)
                with col1:
                    txtidentificacion = st.number_input('ID', min_value=1, step=1, key="reg_id")
                    txttipo = st.text_input('Tipo', key="reg_tipo")
                    txtNombre = st.text_input('Nombre completo', key="reg_nombre")
                    txtDireccion = st.text_input('Dirección', key="reg_dir")
                with col2:
                    txttelefono = st.number_input('Número de Teléfono', min_value=0, step=1, key="reg_tel")
                    txtcorreo = st.text_input('Correo electrónico', key="reg_correo")
                    txtfecha_regitro = st.date_input('Fecha de Registro', value=datetime.today(), key="reg_fecha")
                    txtestado = st.text_input('Estado', value="Activo", key="reg_estado")

                btnGuardar = st.form_submit_button('Guardar Persona', type='primary')

                if btnGuardar:
                    if not txtNombre or not txtidentificacion:
                        st.error("ID y Nombre son obligatorios.")
                    else:
                        datos = {
                            'id': int(txtidentificacion),
                            'tipo': txttipo,
                            'nombres': txtNombre,
                            'direccion': txtDireccion,
                            'num_telefono': int(txttelefono) if txttelefono else None,
                            'correo': txtcorreo,
                            'fecha_registro': txtfecha_regitro,
                            'estado': txtestado,
                        }
                        self.insertar_persona(datos)
                        st.rerun()

        with tab2:
            st.header("Lista de Personas Registradas")
            df = self.obtener_personas()

            if not df.empty:
                st.dataframe(df, use_container_width=True)

                st.subheader("Editar o Eliminar Persona")
                ids_disponibles = df['id'].tolist()
                selected_id = st.selectbox("Selecciona el ID de la persona a modificar", options=ids_disponibles)

                if selected_id:
                    persona = df[df['id'] == selected_id].iloc[0]

                    with st.form("form_editar"):
                        col1, col2 = st.columns(2)
                        with col1:
                            new_tipo = st.text_input('Tipo', value=persona['tipo'])
                            new_nombre = st.text_input('Nombre', value=persona['nombres'])
                            new_direccion = st.text_input('Dirección', value=persona['direccion'])
                            new_telefono = st.number_input('Número de Teléfono', 
                                                           value=int(persona['num_telefono']) if pd.notna(persona['num_telefono']) else 0)
                        with col2:
                            new_correo = st.text_input('Correo', value=persona['correo'] or "")
                            new_fecha = st.date_input('Fecha de Registro', value=pd.to_datetime(persona['fecha_registro']))
                            new_estado = st.text_input('Estado', value=persona['estado'])

                        col_btn1, col_btn2 = st.columns(2)
                        with col_btn1:
                            btn_actualizar = st.form_submit_button("Actualizar", type="primary")
                        with col_btn2:
                            btn_eliminar = st.form_submit_button("Eliminar", type="secondary")

                        if btn_actualizar:
                            nuevos_datos = {
                                'tipo': new_tipo,
                                'nombres': new_nombre,
                                'direccion': new_direccion,
                                'num_telefono': int(new_telefono),
                                'correo': new_correo,
                                'fecha_registro': new_fecha,
                                'estado': new_estado,
                            }
                            if self.actualizar_persona(selected_id, nuevos_datos):
                                st.rerun()

                        if btn_eliminar:
                            if st.session_state.get('confirmar_eliminar') == selected_id:
                                self.eliminar_persona(selected_id)
                                if 'confirmar_eliminar' in st.session_state:
                                    del st.session_state.confirmar_eliminar
                                st.rerun()
                            else:
                                st.session_state.confirmar_eliminar = selected_id
                                st.warning("⚠️ ¿Estás seguro? Presiona 'Eliminar' nuevamente para confirmar.")
            else:
                st.info("No hay personas registradas en la base de datos.")

if __name__ == "__main__":
    PPersona()