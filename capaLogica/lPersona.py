from typing import List, Dict, Any
from capaDatos.dPersona import DPersona


class LPersona:
    def __init__(self):
        self.dPersona = DPersona()

    def mostrar_personas(self) -> List[Dict[str, Any]]:
        try:
            return self.dPersona.mostrarPersona()
        except Exception as e:
            raise Exception(f"Error al obtener la lista de personas: {str(e)}")

    def insertar_persona(self, persona: Dict[str, Any]) -> bool:
        doc = persona.get("docidentidad", "").strip()
        nombres = persona.get("nombres", "").strip()
        edad = persona.get("edad")

        if not doc or not nombres:
            raise ValueError("El documento de identidad y el nombre son obligatorios.")

        if not isinstance(edad, int) or edad < 0 or edad > 120:
            raise ValueError("La edad debe ser un número entero entre 0 y 120.")

        if not doc.isdigit():
            raise ValueError("El documento de identidad debe contener solo números.")

        persona_normalizada = {
            "docidentidad": doc,
            "nombres": nombres.title(),
            "edad": edad
        }

        try:
            return self.dPersona.insertarPersona(persona_normalizada)
        except Exception as e:
            mensaje_error = str(e)
            if "duplicate" in mensaje_error.lower() or "unique" in mensaje_error.lower():
                raise Exception("Ya existe una persona con ese documento de identidad.")
            raise Exception(f"No se pudo registrar la persona: {mensaje_error}")

    def actualizar_persona(self, doc_identidad: str, persona: Dict[str, Any]) -> bool:
        doc = persona.get("docidentidad", doc_identidad).strip()
        nombres = persona.get("nombres", "").strip()
        edad = persona.get("edad")

        if not nombres:
            raise ValueError("El nombre es obligatorio.")

        if not isinstance(edad, int) or edad < 0 or edad > 120:
            raise ValueError("La edad debe ser un número entero entre 0 y 120.")

        if not doc.isdigit():
            raise ValueError("El documento de identidad debe contener solo números.")

        persona_normalizada = {
            "docidentidad": doc,
            "nombres": nombres.title(),
            "edad": edad
        }

        try:
            return self.dPersona.actualizarPersona(doc_identidad, persona_normalizada)
        except Exception as e:
            raise Exception(f"No se pudo actualizar la persona: {str(e)}")

    def eliminar_persona(self, doc_identidad: str) -> bool:
        try:
            return self.dPersona.eliminarPersona(doc_identidad)
        except Exception as e:
            raise Exception(f"No se pudo eliminar la persona: {str(e)}")