import json

def cargar_json() -> list[dict]:
    '''
    Brief:
        Carga usuarios desde un archivo .json y los
        convierte en una coleccion.

    Parametros:
        No recibe parametros.

    Retorna:
        list: Lista de diccionarios.
    '''
    archivo = open('usuarios_j.json', 'r',)
    datos = json.load(archivo)
    archivo.close()
    return datos