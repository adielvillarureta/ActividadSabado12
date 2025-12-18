import pandas as pd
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
                return response.data  # Lista de diccionarios para SELECT
            return response  # Objeto completo para insert/update/delete (útil para ver count, etc.)
        
        except Exception as e:
            error_msg = f"Error en consulta a tabla '{self.__nombreTabla}': {str(e)}"
            raise Exception(error_msg) from e

    def mostrarPersona(self) -> pd.DataFrame:

        consulta = self.__db.table(self.__nombreTabla).select("*")
        datos = self.__ejecutar_consulta(consulta, es_select=True)
        
        # Convertimos directamente a DataFrame para facilitar su uso en la capa superior
        return pd.DataFrame(datos)

    def insertarPersona(self, persona: Dict[str, Any]) -> bool:

        try:
            consulta = self.__db.table(self.__nombreTabla).insert(persona)
            respuesta = self.__ejecutar_consulta(consulta, es_select=False)
            
            # En Supabase, si la inserción es exitosa, 'count' suele ser 1
            return respuesta.count > 0 if hasattr(respuesta, 'count') else True
        
        except Exception as e:
            # Errores comunes: violación de unique constraint (duplicado), validación, etc.
            if "duplicate key value" in str(e).lower() or "unique" in str(e).lower():
                raise Exception("Ya existe una persona con ese documento de identidad.") from e
            raise e  # Re-lanzamos otros errores