from typing import List, Dict, Any
from conexion import ConexionDB


class DPersona:
    def __init__(self):
        self.__db = ConexionDB().conexionSupabase()
        self.__nombreTabla = 'cliente'

    def __ejecutar_consulta(self, consulta, es_select: bool = False) -> Any:
        try:
            response = consulta.execute()
            if es_select:
                return response.data  # Lista de dicts
            return response
        except Exception as e:
            raise Exception(f"Error en consulta a '{self.__nombreTabla}': {str(e)}") from e

    def mostrarPersona(self) -> List[Dict[str, Any]]:
        consulta = self.__db.table(self.__nombreTabla).select("*")
        return self.__ejecutar_consulta(consulta, es_select=True)

    def insertarPersona(self, persona: Dict[str, Any]) -> bool:
        try:
            consulta = self.__db.table(self.__nombreTabla).insert(persona)
            respuesta = self.__ejecutar_consulta(consulta)
            return hasattr(respuesta, 'count') and respuesta.count > 0
        except Exception as e:
            if "duplicate" in str(e).lower() or "unique" in str(e).lower():
                raise Exception("Ya existe una persona con ese documento de identidad.")
            raise e

    def actualizarPersona(self, doc_identidad: str, persona: Dict[str, Any]) -> bool:
        try:
            consulta = self.__db.table(self.__nombreTabla).update(persona).eq('docidentidad', doc_identidad)
            respuesta = self.__ejecutar_consulta(consulta)
            return hasattr(respuesta, 'count') and respuesta.count > 0
        except Exception as e:
            raise Exception(f"Error al actualizar: {str(e)}")

    def eliminarPersona(self, doc_identidad: str) -> bool:
        try:
            consulta = self.__db.table(self.__nombreTabla).delete().eq('docidentidad', doc_identidad)
            respuesta = self.__ejecutar_consulta(consulta)
            return hasattr(respuesta, 'count') and respuesta.count > 0
        except Exception as e:
            raise Exception(f"Error al eliminar: {str(e)}")