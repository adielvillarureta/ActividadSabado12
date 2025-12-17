import streamlit as st
from capaLogica.lPersona import LPersona


class PPersona:
    def __init__(self):
        self.lPersona = LPersona()
        self.construir_interfaz()

    def construir_interfaz(self):
        st.title("📝 Registro de Personas")
        st.markdown("### Complete el formulario para registrar una nueva persona")

        # Formulario de registro
        with st.form(key="formulario_registro", clear_on_submit=True):
            col1, col2 = st.columns(2)

            with col1:
                doc_identidad = st.text_input(
                    "Documento de Identidad *",
                    placeholder="Ej: 12345678",
                    help="Número de documento sin puntos ni guiones"
                )
                nombre = st.text_input(
                    "Nombre Completo *",
                    placeholder="Ej: Juan Pérez"
                )

            with col2:
                edad = st.number_input(
                    "Edad *",
                    min_value=0,
                    max_value=120,
                    step=1,
                    help="Edad en años"
                )

            submitted = st.form_submit_button("💾 Guardar Persona", type="primary", use_container_width=True)

            if submitted:
                self.procesar_guardado(doc_identidad, nombre, edad)

        st.divider()
        st.subheader("📋 Lista de Personas Registradas")
        self.mostrar_personas()

    def procesar_guardado(self, doc_identidad: str, nombre: str, edad: int):
        # Validaciones
        if not doc_identidad.strip() or not nombre.strip():
            st.error("❌ El documento de identidad y el nombre son obligatorios.")
            return

        if edad < 0 or edad > 120:
            st.error("❌ La edad debe estar entre 0 y 120 años.")
            return

        if not str(edad).isdigit() or edad != int(edad):
            st.error("❌ La edad debe ser un número entero.")
            return

        # Crear diccionario del cliente
        persona = {
            "docidentidad": doc_identidad.strip(),
            "nombres": nombre.strip().title(),
            "edad": int(edad)
        }

        try:
            resultado = self.lPersona.insertarPersona(persona)
            if resultado:
                st.success(f"✅ Persona '{nombre.strip().title()}' registrada correctamente.")
                st.balloons()  # Efecto visual divertido
                st.rerun()  # Recarga la página para mostrar la nueva persona inmediatamente
            else:
                st.warning("⚠️ No se pudo registrar la persona. Posible duplicado o error interno.")
        except Exception as e:
            st.error(f"❌ Error al guardar: {str(e)}")

    def mostrar_personas(self):
        try:
            lista_personas = self.lPersona.mostrarPersona()
            if lista_personas.empty:
                st.info("ℹ️ No hay personas registradas aún.")
                return

            # Mejora visual del dataframe
            st.dataframe(
                lista_personas,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "docidentidad": st.column_config.TextColumn("Documento"),
                    "nombres": st.column_config.TextColumn("Nombre Completo"),
                    "edad": st.column_config.NumberColumn("Edad", format="%d años")
                }
            )
        except Exception as e:
            st.error(f"Error al cargar las personas: {str(e)}")