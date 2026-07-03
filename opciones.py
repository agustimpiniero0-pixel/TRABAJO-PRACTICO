from menus import*
from lista_usuarios import*
import random
from juego import adivina_numero
from convertir_json import *

def opciones_jugador(lista: list, lista2: list[dict]) -> int:
    '''
    Brief:
        define variables que indican
        opciones seleccionadas 
        por el usuario.

    Parametros:
        lista: list.
        lista2: list[dict] una lista de diccionarios.

    Retorna:
        int: retorna la eleccion del
        usuario en un entero.
    '''
    opcion = menu_jugador()
    
    if opcion == '1':
        print('---DATOS PERSONALES---')
        print(f'Id: {lista['id']}')
        print(f'Mail: {lista['mail']}')
        print(f'Contraseña: {lista['password']}')
        print(f'Rol: {lista['rol']}')
        print(f'Nombre: {lista['nombre']}')
        print(f'Apellido: {lista['apellido']}')
        print(f'Edad: {lista['edad']}')
        print(f'Nacionalidad: {lista['nacionalidad']}')
        print(f'D.N.I: {lista['dni']}')
        print(f'Fecha de registro: {lista['fecha_registro']}')
        print(f'Activo: {lista['activo']}')
        print('-----------')
        print('\n')
        return 1
    
    elif opcion == '2':
        print('Bienvenido a -----ADIVINAR EL NUMERO SIMULATOR 2024-----')
        print('\n')
        print('El usuario tiene multiples intentos para\n' \
                    'adivinar el numero misterioso.\n' \
                    'Dependiendo de en cuantos intengos lo adivine,\n' \
                    'sumara mas o menos puntos.\n' \
                    'En caso de no adivinar en ningun intengo el\n' \
                    'puntaje sera 0.\n' \
                    'Hay opciones para la dificultad.\n'
                    )  
        print('PREPARATE PARA UN HUMOR EXAGERADAMENTE FRENETICO')
        print('\n')
        
        respuesta = input('Desea jugar?(si/no): ')

        while respuesta != 'si' and respuesta != 'no':
            print('ERROR, Ingrese una opcion valida.')
            respuesta = input('Desea jugar?(si/no): ')
        
        if respuesta == 'no':
            print('Okay, no me sorprende...')
            return

        else:
            print('Asi me gusta!')
            print('--------')
            dificultad = input('Elegi la dificultad:\n' \
                        '1. Soy un bebe y quiero practicar.\n' \
                        '2. No soy tan lloron.\n' \
                        '3. Mama estoy creciendo.\n' \
                        '4. Me gusta la timba.\n' \
                        '5. Soy masoquista (ni un bot podria).\n' \
                        'RESPONDA CON 1,2,3,4 o 5.\n'
                        )  

        opciones = ['1','2','3','4','5']
        
        valido = False

        for i in range(len(opciones)):
            if dificultad == opciones[i]:
                valido = True

        while valido == False:
            print('\n')
            print('ERROR, ingrese una opcion valida')
            dificultad = input('Elegi la dificultad:\n' \
                        '1. Soy un bebe y quiero practicar.\n' \
                        '2. No soy tan lloron.\n' \
                        '3. Mama estoy creciendo.\n' \
                        '4. Me gusta la timba.\n' \
                        '5. Soy masoquista (ni un bot podria).\n' \
                        'RESPONDA CON 1,2,3,4 o 5.\n'
                        )  
            valido = False
            for i in opciones:
                if dificultad == i:
                    valido = True
            
        dificultad_real = 0
        
        if dificultad == '1':
            dificultad_real = 10
        
        elif dificultad == '2':
            dificultad_real = 6
        
        elif dificultad == '3':
            dificultad_real = 4
        
        elif dificultad == '4':
            dificultad_real = 2
        
        else:
            dificultad_real = 1

        print('\n')

        puntaje = adivina_numero(dificultad_real)

        if puntaje == -1:
            print('No se guarda puntaje (juego abandonado).')

        else:
            if puntaje > lista['puntaje']:
                lista['puntaje'] = puntaje
                guardar_json(lista2)
                print('Nuevo record.')
            else:
                print('No superaste tu mejor puntaje.')
        return 2
    

    elif opcion == '3':

        print("----- TOP 10 PUNTAJES -----")
        print()

        ordenados = sorted(lista2, key=lambda u: u['puntaje'], reverse=True)

        contador = 0

        for usuario in ordenados:

            print(f'{contador + 1}. {usuario['nombre']} - {usuario['puntaje']} puntos')

            contador += 1

            if contador == 10:
                break
        return 3
    
    elif opcion == '4':
        return 4
        
            







def opciones_admin(lista: list[dict]) -> int:
    '''
    Brief:
        define variables que indican
        opciones seleccionadas 
        por el usuario.

    Parametros:
        lista: list[dict] una lista de diccionarios.

    Retorna:
        int: retorna la eleccion del
        usuario en un entero.
    '''
    
    opcion = menu_admin()

    if opcion == '1':

        print('----MENU DE ESTADISTICAS----')

        menu = input('Que desea hacer?\n' \
                    '1. Determinar el usuario más joven.\n' \
                    '2. Determinar el usuario de mayor edad.\n' \
                    '3. Calcular la cantidad total de usuarios registrados.\n' \
                    '4. Mostrar la cantidad de usuarios mayores de una edad determinada.\n' \
                    '5. Determinar si existe un usuario con un nombre específico.\n' \
                    'RESPONDA CON 1,2,3,4 o 5.\n'
                    )  

        opciones = ['1','2','3','4','5']
        
        valido = False

        for i in range(len(opciones)):
            if menu == opciones[i]:
                valido = True

        while valido == False:
            print('\n')
            print('ERROR, ingrese una opcion valida')
            menu = input('Que desea hacer?\n' \
                        '1. Determinar el usuario más joven.\n' \
                        '2. Determinar el usuario de mayor edad.\n' \
                        '3. Calcular la cantidad total de usuarios registrados.\n' \
                        '4. Mostrar la cantidad de usuarios mayores de una edad determinada.\n' \
                        '5. Determinar si existe un usuario con un nombre específico.\n' \
                        'RESPONDA CON 1,2,3,4 o 5.\n'
                        )  
            valido = False
            for i in opciones:
                if menu == i:
                    valido = True
        print('\n')

        if menu == '1':

            usuario_mas_joven = lista[0]
            menor_edad = lista[0]['edad']

            for usuario in lista:
                if usuario['edad'] < menor_edad:
                    menor_edad = usuario['edad']
                    usuario_mas_joven = usuario

            print('Usuario mas joven:')
            print('-------')
            print(f'Nombre: {usuario_mas_joven['nombre']}')
            print('-------')
            print(f'Apellido: {usuario_mas_joven['apellido']}')
            print('-------')
            print(f'Edad: {usuario_mas_joven['edad']}')
            print('\n')
        
        elif menu == '2':
            usuario_mas_grande = lista[0]
            mayor_edad = lista[0]['edad']

            for usuario in lista:
                if usuario['edad'] > mayor_edad:
                    mayor_edad = usuario['edad']
                    usuario_mas_grande = usuario

            print('Usuario de mayor edad:')
            print('-------')
            print(f'Nombre: {usuario_mas_grande['nombre']}')
            print('-------')
            print(f'Apellido: {usuario_mas_grande['apellido']}')
            print('-------')
            print(f'Edad: {usuario_mas_grande['edad']}')
            print('\n')
        
        elif menu == '3':
            cantidad_usuarios = len(lista)
            print('Cantidad total de usuarios registrados:', cantidad_usuarios)
            print('\n')
        
        elif menu == '4':
            edad = int(input('Ingrese la edad: '))
            cantidad = 0

            for usuario in lista:
                if usuario['edad'] > edad:
                    cantidad += 1

            print(f'Hay {cantidad} usuarios mayores de {edad} años.')
            print('\n')
        
        else:
            nombre = input('Ingrese el nombre del usuario: ')

            encontrado = False

            for usuario in lista:
                if usuario["nombre"] == nombre:
                    encontrado = True

                    print('Usuario encontrado:')
                    print('----------')
                    print(f'Nombre: {usuario['nombre']}')
                    print(f'Apellido: {usuario['apellido']}')
                    print(f'Mail: {usuario['mail']}')
                    print(f'Edad: {usuario['edad']}')
                    print('----------')
                    print('\n')
                    break

            if encontrado == False:
                print('Usuario inexistente.')
                print('\n')
    
    elif opcion == '2':

        mail = input('Ingrese el mail del usuario a modificar: ')

        encontrado = False

        for usuario in lista:

            if usuario['mail'] == mail:

                encontrado = True

                menu = input('Que desea modificar?\n'
                            '1. Mail.\n'
                            '2. Contraseña.\n'
                            '3. Rol.\n'
                            '4. Nombre.\n'
                            '5. Apellido.\n'
                            '6. Edad.\n'
                            '7. Nacionalidad.\n'
                            '8. D.N.I.\n'
                            'Responda con 1,2,3,4,5,6,7 u 8.\n'
                            )

                if menu == '1':
                    usuario['mail'] = input('Nuevo mail: ')
                    guardar_json(lista)

                elif menu == '2':
                    usuario['password'] = input('Nueva contraseña: ')
                    guardar_json(lista)

                elif menu == '3':
                    usuario['rol'] = input('Nuevo rol: ')
                    guardar_json(lista)

                elif menu == '4':
                    usuario['nombre'] = input('Nuevo nombre: ')
                    guardar_json(lista)

                elif menu == '5':
                    usuario['apellido'] = input('Nuevo apellido: ')
                    guardar_json(lista)

                elif menu == '6':
                    usuario['edad'] = int(input('Nueva edad: '))
                    guardar_json(lista)

                elif menu == '7':
                    usuario['nacionalidad'] = input('Nueva nacionalidad: ')
                    guardar_json(lista)

                elif menu == '8':
                    usuario['dni'] = int(input('Nuevo D.N.I: '))
                    guardar_json(lista)

                print('Usuario modificado correctamente.')
                break

        if not encontrado:
            print('No existe un usuario con ese mail.')

    elif opcion == '3':

        mail = input('Ingrese el mail del usuario que desea eliminar: ')
        print('\n')

        encontrado = False

        for usuario in lista:

            if usuario['mail'] == mail:

                encontrado = True

                print('Usuario encontrado:')
                print('----------')
                print(f'Nombre: {usuario['nombre']}')
                print(f'Apellido: {usuario['apellido']}')
                print(f'Mail: {usuario['mail']}')
                print('----------')

                confirmar = input('Esta seguro que desea eliminarlo? (si/no): ')

                while confirmar != 'si' and confirmar != 'no':
                    confirmar = input('ERROR. si/no: ')

                if confirmar == 'si':
                    lista.remove(usuario)
                    guardar_json(lista)
                    print('Usuario eliminado exitosamente.')
                else:
                    print('Se cancelo la eliminacion.')

                break

        if not encontrado:
            print('No existe un usuario con ese mail.')

    elif opcion == '4':
        return 4
