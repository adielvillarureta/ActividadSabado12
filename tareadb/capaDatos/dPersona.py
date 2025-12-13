from conexion import ConexionDB

class DPersona:
    def __init__(self):
        self.__db = ConexionDB().conexionSupabase()
        self.__nombreTabla = 'cliente'


    def __ejecutarConsultas(self, consulta, tipoconsulta =None):
        try:
           if tipoconsulta == 'SELECT':
                return consulta.execute().data
           else:
               return consulta.execute()
        except Exception as e:
            return f'error: {e}'

    def mostrarPersona(self):
        consulta = self.__db.table(self.__nombreTabla).select('*')
        return self.__ejecutarConsultas(consulta, 'SELECT')
    
    def insertarPersona(self,cliente: dict):
        consulta = self.__db.table(self.__nombreTabla).insert(cliente)
        return self.__ejecutarConsultas(consulta)
