def menu_opciones() -> str:
    '''
    Brief:
        Datos ingresados por el usuario
        definen una variable
    Parametros:
        No se ingresan parametros.
    Retorna:
        tipo: Variable tipo str.
    '''

    menu = input('Que desea hacer?\n' \
                '1. Registrarse como nuevo usuario.\n' \
                '2. Iniciar Sesion.\n' \
                '3. Salir del sistema.\n' \
                'RESPONDA CON 1,2 o 3.\n'
                )  

    opciones = ['1','2','3']
    
    valido = False

    for i in range(len(opciones)):
        if menu == opciones[i]:
            valido = True

    while valido == False:
        print('\n')
        print('ERROR, ingrese una opcion valida')
        menu = input('Que desea hacer?\n' \
                    '1. Registrarse como nuevo usuario.\n' \
                    '2. Iniciar Sesion.\n' \
                    '3. Salir del sistema.\n' \
                    'RESPONDA CON 1,2 o 3.\n'
                    )

        valido = False
        for i in opciones:
            if menu == i:
                valido = True
    print('\n')
    
    return menu


def menu_jugador() -> str:
    '''
    Brief:
        Datos ingresados por el usuario
        definen una variable
    Parametros:
        No se ingresan parametros.
    Retorna:
        tipo: Variable tipo str.
    '''

    print('----MENU DE JUGADOR----')

    menu = input('Que desea hacer?\n' \
                '1. Ver datos personales.\n' \
                '2. Jugar minijuego.\n' \
                '3. Ver puntajes.\n' \
                '4. Cerrar sesion.\n' \
                'RESPONDA CON 1,2,3 o 4.\n'
                )  

    opciones = ['1','2','3','4']
    
    valido = False

    for i in range(len(opciones)):
        if menu == opciones[i]:
            valido = True

    while valido == False:
        print('\n')
        print('ERROR, ingrese una opcion valida')
        menu = input('Que desea hacer?\n' \
                    '1. Ver datos personales.\n' \
                    '2. Jugar minijuego.\n' \
                    '3. Ver puntajes.\n' \
                    '4. Cerrar sesion.\n' \
                    'RESPONDA CON 1,2,3 o 4.\n'
                    )  
        valido = False
        for i in opciones:
            if menu == i:
                valido = True
    print('\n')
    
    return menu




def menu_admin() -> str:
    '''
    Brief:
        Datos ingresados por el usuario
        definen una variable
    Parametros:
        No se ingresan parametros.
    Retorna:
        tipo: Variable tipo str.
    '''

    print('----MENU DE ADMINISTRADOR----')

    menu = input('Que desea hacer?\n' \
                '1. Ver estadisticas.\n' \
                '2. Modificar usuario.\n' \
                '3. Eliminar usuario.\n' \
                '4. Cerrar sesion.\n' \
                'RESPONDA CON 1,2,3 o 4.\n'
                )  

    opciones = ['1','2','3','4']
    
    valido = False

    for i in range(len(opciones)):
        if menu == opciones[i]:
            valido = True

    while valido == False:
        print('\n')
        print('ERROR, ingrese una opcion valida')
        menu = input('Que desea hacer?\n' \
                    '1. Ver estadisticas.\n' \
                    '2. Modificar usuario.\n' \
                    '3. Eliminar usuario.\n' \
                    '4. Cerrar sesion.\n' \
                    'RESPONDA CON 1,2,3 o 4.\n'
                    )  
        valido = False
        for i in opciones:
            if menu == i:
                valido = True
    print('\n')
    
    return menu