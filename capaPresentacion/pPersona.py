import streamlit as st
from capaLogica.lPersona import LPersona


class PPersona:
    def __init__(self):
        self.lPersona = LPersona()
        self.construir_interfaz()

    def construir_interfaz(self):
        st.title("📝 Registro de Personas")
        st.markdown("### Complete el formulario para registrar una nueva persona")

        with st.form(key="formulario_registro", clear_on_submit=True, border=True):
            col1, col2 = st.columns(2)

            with col1:
                doc_identidad = st.text_input(
                    "Documento de Identidad *",
                    placeholder="Ej: 12345678",
                    help="Solo números, sin puntos ni guiones",
                    max_chars=15
                ).strip()

                nombre = st.text_input(
                    "Nombre Completo *",
                    placeholder="Ej: Juan Pérez",
                    help="Nombre y apellido"
                ).strip()

            with col2:
                edad = st.number_input(
                    "Edad *",
                    min_value=0,
                    max_value=120,
                    step=1,
                    value=18,
                    help="Edad en años completos"
                )

            submitted = st.form_submit_button(
                "💾 Guardar Persona",
                type="primary",
                use_container_width=True
            )

            if submitted:
                self.procesar_guardado(doc_identidad, nombre, edad)

        st.divider()
        st.subheader("📋 Lista de Personas Registradas")
        self.mostrar_personas()

    def procesar_guardado(self, doc_identidad: str, nombre: str, edad: int):
        if not doc_identidad or not nombre:
            st.error("❌ El documento de identidad y el nombre son obligatorios.")
            return

        persona = {
            "docidentidad": doc_identidad,
            "nombres": nombre,
            "edad": int(edad)
        }

        try:
            self.lPersona.insertar_persona(persona)
            st.success(f"✅ Persona '{nombre.title()}' registrada correctamente.")
            st.balloons()
            st.rerun()
        except ValueError as ve:
            st.error(f"❌ {str(ve)}")
        except Exception as e:
            mensaje = str(e).lower()
            if "documento" in mensaje and ("existe" in mensaje or "duplicate" in mensaje or "unique" in mensaje):
                st.warning("⚠️ " + str(e))
            else:
                st.error(f"❌ Error inesperado: {str(e)}")

    def mostrar_personas(self):
        try:
            personas = self.lPersona.mostrar_personas()

            if not personas:
                st.info("ℹ️ No hay personas registradas aún.")
                return

            for idx, p in enumerate(personas):
                with st.expander(f"{p['nombres']} (Doc: {p['docidentidad']})"):
                    col_edit1, col_edit2 = st.columns(2)

                    with col_edit1:
                        new_doc = st.text_input("Documento", value=p['docidentidad'], key=f"doc_{idx}")
                        new_nombre = st.text_input("Nombre Completo", value=p['nombres'], key=f"nombre_{idx}")

                    with col_edit2:
                        new_edad = st.number_input("Edad", value=p['edad'], min_value=0, max_value=120, key=f"edad_{idx}")

                    col_btn1, col_btn2 = st.columns(2)

                    with col_btn1:
                        if st.button("Actualizar", key=f"update_{idx}"):
                            updated_persona = {
                                "docidentidad": new_doc,
                                "nombres": new_nombre,
                                "edad": new_edad
                            }
                            self.lPersona.actualizar_persona(p['docidentidad'], updated_persona)
                            st.success("✅ Actualizado correctamente.")
                            st.rerun()

                    with col_btn2:
                        if st.button("Eliminar", key=f"delete_{idx}"):
                            self.lPersona.eliminar_persona(p['docidentidad'])
                            st.success("✅ Eliminado correctamente.")
                            st.rerun()

            st.caption(f"Total de personas registradas: **{len(personas)}**")

        except Exception as e:
            st.error(f"❌ Error al cargar la lista de personas: {str(e)}")