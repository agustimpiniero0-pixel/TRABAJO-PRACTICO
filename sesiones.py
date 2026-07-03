def iniciar_sesion(lista: list) -> dict:
    
    while True:
        usuario_registrado = {}
        email = input('Email: ')
        password = input('Contraseña: ')

        encontrado = 0

        for datos in lista:

            if datos['mail'] == email and datos['password'] == password:
                encontrado = 1
                usuario_registrado = datos

                print('\n')
                print('Bienvenido', datos["nombre"])
                print('----------')

                if datos['rol'] == 'admin':
                    print('Ha iniciado sesion como administrador.')

                else:
                    print('Ha iniciado sesion como jugador.')

                break

        if encontrado == 1:
            break

        print('-----')
        print('ERROR')
        print('-----')
        print('Email o contraseña incorrectos.\n')

    print('\n')

    return usuario_registrado



def registrar_usuario(lista: list) -> None:

    mail = input('ingrese su Email: ')
    while '@' not in mail or '.com' not in mail:
        print('-----')
        print('ERROR')
        print('-----')
        print('Ingrese un Email valido.')
        print('\n')
        mail = input('ingrese su Email: ')
    print('\n')
    
    password = input('Cree una contraseña: ')
    while password == '':
        print('-----')
        print('ERROR')
        print('-----')
        print('La contraseña debe tener al menos un caracter.')
        print('\n')
        password = input('Cree una contraseña: ')
    print('\n')
    
    rol = input('Ingrese su rol (jugador/admin): ')
    while rol != 'jugador' and rol != 'admin':
        print('-----')
        print('ERROR')
        print('-----')
        print('Ingrese rol valido.')
        print('\n')
        rol = input('Ingrese su rol (jugador/admin): ')
    print('\n')
    
    nombre = input('Ingrese su nombre: ')
    while nombre == '':
        print('-----')
        print('ERROR')
        print('-----')
        print('El nombre es un campo obligatorio.')
        print('\n')
        nombre = input('Ingrese su nombre: ')
    print('\n')
    
    apellido = input('Ingrese su apellido: ')
    while apellido == '':
        print('-----')
        print('ERROR')
        print('-----')
        print('El apellido es un campo obligatorio.')
        apellido = input('Ingrese su apellido: ')
    print('\n')
    
    edad = int(input('Ingrese su edad: '))
    while edad < 1:
        print('-----')
        print('ERROR')
        print('-----')
        print('La edad es un campo obligatorio y no puede ser 0.')
        edad = int(input('Ingrese su edad: '))
    print('\n')
    
    nacionalidad = input('Ingrese su nacionalidad: ')
    while nacionalidad == '':
        print('-----')
        print('ERROR')
        print('-----')
        print('La nacionalidad es un campo obligatorio.')
        nacionalidad = input('Ingrese su nacionalidad: ')
    print('\n')
    
    dni = int(input('Ingrese su D.N.I: '))
    while dni == '':
        print('-----')
        print('ERROR')
        print('-----')
        print('El D.N.I es un campo obligatorio.')
        dni = int(input('Ingrese su D.N.I: '))
    print('\n')

    usuario_nuevo = {
        'id': lista[len(lista)-1]['id'] + 1,
        'mail': mail,
        'password': password,
        'rol': rol,
        'nombre': nombre,
        'apellido': apellido,
        'edad': edad,
        'nacionalidad': nacionalidad,
        'dni': dni,
        'fecha_registro': '2026-07-03',
        'activo': True,
        'puntaje': 0
    }

    lista.append(usuario_nuevo)

    print('----USUARIO REGISTRADO EXITOSAMENTE----')
    print('-----------------------')
    print('Ya puede iniciar sesion')
    print('\n')
