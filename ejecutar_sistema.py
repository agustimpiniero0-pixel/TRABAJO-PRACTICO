from cargar_archivo import cargar_json
from convertir_json import guardar_json
from menus import menu_opciones
from sesiones import iniciar_sesion
from opciones import opciones_jugador, opciones_admin
from sesiones import registrar_usuario


def ejecutar_menu_jugador(usuario, usuarios):
    while True:
        respuesta = opciones_jugador(usuario, usuarios)
        if respuesta == 4:
            print('CERRANDO SESION...')
            print()
            break


def ejecutar_menu_admin(usuarios):
    while True:
        respuesta = opciones_admin(usuarios)
        if respuesta == 4:
            print('CERRANDO SESION...')
            print()
            break


def ejecutar_sistema():

    usuarios = cargar_json()

    print('---BIENVENIDO/A---')

    opcion = menu_opciones()

    while True:

        if opcion == '1':
            registrar_usuario(usuarios)
            guardar_json(usuarios)

        elif opcion == '2':
            usuario = iniciar_sesion(usuarios)

            if usuario['rol'] == 'jugador':
                ejecutar_menu_jugador(usuario, usuarios)
            else:
                ejecutar_menu_admin(usuarios)

        elif opcion == '3':
            print('---SALIENDO DEL SISTEMA---')
            break

        opcion = menu_opciones()

ejecutar_sistema()
# ARRANQUE
