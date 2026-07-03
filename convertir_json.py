import json

def guardar_json(lista: list[dict]) -> None:
    '''
    Brief:
        Transforma una lista en un
        archivo .json.

    Parametros:
        list: lista de diccionarios.

    Retorna:
        None: no retorna valores.
    '''
    archivo = open('usuarios_j.json', 'w',)
    json.dump(lista, archivo, indent=4,)
    archivo.close()