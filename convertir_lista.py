from lista_usuarios import *

def convertir_usuarios(lista: list) -> list[dict]:
    '''
    Brief:
        convierte una lista en una
        lista de diccionarios.

    Parametros:
        lista: recibe una lista.

    Retorna:
        list: Lista de diccionarios.
    '''

    lista_diccionarios = []

    for usuario in lista:

        diccionario = {
            'id': usuario[0],
            'mail': usuario[1],
            'password': usuario[2],
            'rol': usuario[3],
            'nombre': usuario[4],
            'apellido': usuario[5],
            'edad': usuario[6],
            'nacionalidad': usuario[7],
            'dni': usuario[8],
            'fecha_registro': usuario[9],
            'activo': usuario[10],
            'puntaje': 0
        }

        lista_diccionarios.append(diccionario)

    return lista_diccionarios