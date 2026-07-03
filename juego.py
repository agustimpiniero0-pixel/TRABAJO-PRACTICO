import random

def adivina_numero(dificultad: int) -> int:
    '''
    Brief:
        inicializa un minijuego
        donde el usuario intenta
        adivinar el numero aleatorio
        que escoje la computadora.

    Parametros:
        dificultad: recibe un entero que determina
        la dificultad del minijuego.

    Retorna:
        int: retorna el puntaje del
        jugador en un entero.
    '''
    numero = random.randint(1, 10)
    intentos = []
    puntaje = 100
    max_intentos = dificultad

    print('----- ADIVINA EL NUMERO -----')
    print('Adivine el número del 1 al 10')
    print('Escriba salir para abandonar el juego')
    print('\n')

    while True:

        print(f'Intentos restantes: {max_intentos - len(intentos)}.')

        entrada = input('Adivine: ')
        print('\n')

        if entrada == 'salir':
            print('Juego abandonado.')
            return -1

        intento = int(entrada)
        intentos.append(intento)

        if intento == numero:
            print('Correcto!')
            print(f'Encontraste el numero en {len(intentos)} intentos.')
            print('De pedo...')
            return puntaje

        elif intento < numero:
            print('El número es más grande.')

        else:
            print('El número es más chico.')

        puntaje -= 10

        if len(intentos) == max_intentos:
            print('Perdiste.')
            print('Sos malaso')
            print(f'El número era {numero}.')
            return 0
            
#adivina_numero(5)