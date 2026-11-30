"""
Juego: La habitación 13
Integrante: [Casillas Meza Daniela Sarahi]
Fecha: 30 de noviembre de 2026
Materia: Programación I (V2213) - Universidad de Guadalajara

Minihistoria interactiva de consola con tres etapas:
  1. La habitación: explorar objetos (lista) y encontrar una llave.
  2. El pasillo: elegir camino y cruzar un mapa (matriz 5x5) hasta la salida.
  3. El misterio: responder frente al espejo y conseguir uno de los finales.
"""

import random  # Sirve para elegir cosas al azar (llave, trampas, pistas)
import time    # Sirve para hacer pausas cortas en el texto



# Funciones de apoyo: pausas, validaciones y reglas

def esperar_segundos(segundos):
    """Pausa el programa unos segundos para dar suspenso.

    Parámetro: segundos (int o float).
    No regresa ningún valor.
    """
    time.sleep(segundos)


def pedir_opcion(mensaje, opciones_validas):
    """Pide texto al usuario hasta que escriba una opción válida.

    Evita que el juego falle por textos vacíos o palabras incorrectas.
    Parámetros: mensaje (str), opciones_validas (lista de str).
    Regresa: texto en minúsculas y sin espacios extras (str).
    """
    while True:
        # .strip() quita espacios al inicio y al final; .lower() pasa a minúsculas
        respuesta = input(mensaje).strip().lower()

        if respuesta == "":
            print("No escribiste nada. Intenta de nuevo.")
        elif respuesta in opciones_validas:
            return respuesta
        else:
            print("Opción no válida. Escribe una de estas:", ", ".join(opciones_validas))


def pedir_numero(mensaje, minimo, maximo):
    """Pide un número entero dentro de un rango permitido.

    Revisa que no esté vacío, que sea número y que esté entre mínimo y máximo.
    Parámetros: mensaje (str), minimo (int), maximo (int).
    Regresa: número entero válido (int).
    """
    while True:
        texto = input(mensaje).strip()

        if texto == "":
            print("No escribiste nada. Intenta de nuevo.")
        elif not texto.isdigit():
            # .isdigit() devuelve True solo si todos los caracteres son dígitos (0-9)
            print("Escribe solo un número, sin letras ni símbolos.")
        else:
            numero = int(texto)
            if numero >= minimo and numero <= maximo:
                return numero
            else:
                print(f"El número debe estar entre {minimo} y {maximo}.")


def mostrar_reglas():
    """Muestra el título de la historia y las reglas básicas del juego.

    No recibe parámetros ni regresa valores.
    """
    reglas = [
        "En la habitación tu linterna gasta 1 de energía al revisar o abrir.",
        "En el pasillo tienes 3 vidas: caer en una trampa (T) te cuesta 1 vida.",
        "Encontrar pistas (P) y recordar detalles te da puntos.",
        "Tus decisiones, vidas y puntos determinan el final."
    ]

    print("=" * 36)
    print("         LA HABITACIÓN 13")
    print("=" * 36)
    print("Despiertas en un cuarto oscuro sin saber cómo llegaste.")
    print("Debes encontrar la salida y descubrir qué pasa aquí.\n")
    print("REGLAS:")
    for regla in reglas:
        print(" -", regla)
    print()



# Etapa 2: creación y dibujo del mapa (matriz de 5x5)

def crear_pasillo(ruta):
    """Crea una matriz de 5x5 con casillas vacías, salida, trampas y pistas.

    Símbolos en la matriz:
      '.' = casilla vacía
      'T' = trampa (oculta al jugador)
      'P' = pista
      'S' = salida (en la esquina inferior derecha: fila 4, columna 4)

    Parámetro: ruta (str) -> '1' izquierda (más trampas y pistas), '2' derecha.
    Regresa: matriz (lista de 5 listas con 5 elementos cada una).
    """
    tablero = []

    # Creamos 5 filas, cada una con 5 puntos '.'
    for _ in range(5):
        fila_nueva = []
        for _ in range(5):
            fila_nueva.append(".")
        tablero.append(fila_nueva)

    # Colocamos la salida en la esquina inferior derecha
    tablero[4][4] = "S"

    # Definimos cuántas trampas y pistas habrá según el camino elegido
    if ruta == "1":
        cantidad_trampas = 4
        cantidad_pistas = 3
    else:
        cantidad_trampas = 2
        cantidad_pistas = 1

    # Colocamos las trampas en posiciones libres al azar
    trampas_colocadas = 0
    while trampas_colocadas < cantidad_trampas:
        fila = random.randint(0, 4)
        columna = random.randint(0, 4)

        # Evitamos poner trampas en el inicio (0, 0), salida (4, 4) o casillas ocupadas
        if (fila != 0 or columna != 0) and (fila != 4 or columna != 4):
            if tablero[fila][columna] == ".":
                tablero[fila][columna] = "T"
                trampas_colocadas += 1

    # Colocamos las pistas en otras casillas libres al azar
    pistas_colocadas = 0
    while pistas_colocadas < cantidad_pistas:
        fila = random.randint(0, 4)
        columna = random.randint(0, 4)

        if (fila != 0 or columna != 0) and (fila != 4 or columna != 4):
            if tablero[fila][columna] == ".":
                tablero[fila][columna] = "P"
                pistas_colocadas += 1

    return tablero


def mostrar_pasillo(tablero, fila_jugador, columna_jugador):
    """Imprime el mapa usando ciclos anidados sin mostrar dónde están las trampas.

    Parámetros: tablero (matriz), fila_jugador (int), columna_jugador (int).
    No regresa ningún valor.
    """
    print()
    for fila in range(len(tablero)):
        linea_texto = ""
        for columna in range(len(tablero[fila])):
            if fila == fila_jugador and columna == columna_jugador:
                linea_texto += "[J] "
            elif tablero[fila][columna] == "T":
                # Mostramos '.' para que la trampa siga oculta
                linea_texto += "[.] "
            else:
                linea_texto += "[" + tablero[fila][columna] + "] "
        print(linea_texto)
    print("J = tú | P = pista | S = salida")


def mover_jugador(fila, columna, direccion, total_filas, total_columnas):
    """Calcula la nueva posición si el movimiento está dentro del mapa.

    Parámetros: fila (int), columna (int), direccion (str),
                total_filas (int), total_columnas (int).
    Regresa: (nueva_fila, nueva_columna).
    """
    nueva_fila = fila
    nueva_columna = columna

    if direccion == "w":
        nueva_fila = fila - 1
    elif direccion == "s":
        nueva_fila = fila + 1
    elif direccion == "a":
        nueva_columna = columna - 1
    elif direccion == "d":
        nueva_columna = columna + 1

    # Verificamos que no se salga de los bordes del tablero
    dentro_de_filas = nueva_fila >= 0 and nueva_fila < total_filas
    dentro_de_columnas = nueva_columna >= 0 and nueva_columna < total_columnas

    if dentro_de_filas and dentro_de_columnas:
        return nueva_fila, nueva_columna
    else:
        return fila, columna



# Etapas del juego

def etapa1_habitacion(puntos):
    """Etapa 1: buscar la llave entre varios objetos antes de que se acabe la linterna.

    Parámetro: puntos (int).
    Regresa: (salio_de_habitacion, puntos).
    """
    objetos = ["la mesa", "la cama", "el armario", "la alfombra", "el cuadro"]
    objeto_con_llave = random.choice(objetos)
    objetos_revisados = []
    tiene_llave = False
    energia_linterna = 8

    print("--- ETAPA 1: LA HABITACIÓN ---")

    while True:
        if energia_linterna <= 0:
            print("\nTu linterna se queda sin batería y la oscuridad te rodea.")
            return False, puntos

        print(f"\nEnergía de linterna: {energia_linterna} | Puntos: {puntos}")
        print("¿Qué deseas hacer?")

        # Recorremos la lista con un ciclo for clásico
        for i in range(len(objetos)):
            nombre_objeto = objetos[i]
            if nombre_objeto in objetos_revisados:
                print(f"{i + 1}. Revisar {nombre_objeto} (ya revisado)")
            else:
                print(f"{i + 1}. Revisar {nombre_objeto}")

        opcion_puerta = len(objetos) + 1
        print(f"{opcion_puerta}. Intentar abrir la puerta")

        eleccion = pedir_numero("Elige un número: ", 1, opcion_puerta)

        if eleccion == opcion_puerta:
            energia_linterna -= 1
            if not tiene_llave:
                print("La puerta está cerrada con llave. Sigue buscando.")
                continue  # Vuelve al inicio del while para seguir buscando
            else:
                print("¡La llave abre la puerta! Sales hacia el pasillo.")
                puntos += 10
                break  # Sale del ciclo de la etapa 1

        objeto_elegido = objetos[eleccion - 1]

        if objeto_elegido in objetos_revisados:
            print("Ya revisaste ese lugar. No pierdes energía.")
            continue

        objetos_revisados.append(objeto_elegido)
        energia_linterna -= 1

        if objeto_elegido == objeto_con_llave:
            print(f"¡Encontraste una llave vieja escondida en {objeto_elegido}!")
            tiene_llave = True
            puntos += 10
        elif objeto_elegido == "el cuadro":
            print("Detrás del cuadro ves grabado el número 13. Algo te suena familiar.")
            puntos += 5
        else:
            print(f"Revisas {objeto_elegido}, pero no hay nada aquí.")

    return True, puntos


def etapa2_pasillo(vidas, puntos):
    """Etapa 2: elegir camino y avanzar por el pasillo hasta la salida 'S'.

    Parámetros: vidas (int), puntos (int).
    Regresa: (sobrevivio, vidas, puntos).
    """
    print("\n--- ETAPA 2: EL PASILLO ---")
    print("Frente a ti hay dos caminos:")
    print("1. Izquierda: luz parpadeante (más trampas, pero más pistas)")
    print("2. Derecha: pasillo silencioso (menos trampas, menos pistas)")

    ruta = pedir_opcion("Elige tu camino (1 o 2): ", ["1", "2"])
    tablero = crear_pasillo(ruta)

    fila_actual = 0
    columna_actual = 0
    pasos = 0

    while True:
        mostrar_pasillo(tablero, fila_actual, columna_actual)
        print(f"Vidas: {vidas} | Puntos: {puntos} | Pasos: {pasos}")

        direccion = pedir_opcion(
            "Moverte (w=arriba, s=abajo, a=izquierda, d=derecha): ",
            ["w", "a", "s", "d"]
        )

        nueva_fila, nueva_columna = mover_jugador(
            fila_actual, columna_actual, direccion, len(tablero), len(tablero[0])
        )

        if nueva_fila == fila_actual and nueva_columna == columna_actual:
            print("Hay una pared ahí, no puedes avanzar en esa dirección.")
            continue

        fila_actual = nueva_fila
        columna_actual = nueva_columna
        pasos += 1

        casilla = tablero[fila_actual][columna_actual]

        if casilla == "T":
            vidas -= 1
            puntos -= 5
            if puntos < 0:
                puntos = 0
            # Quitamos la trampa para no repetirla si vuelves a pasar
            tablero[fila_actual][columna_actual] = "."
            print("¡Caíste en una trampa! Pierdes 1 vida y 5 puntos.")

            if vidas <= 0:
                print("Te quedaste sin vidas en el pasillo...")
                return False, vidas, puntos

        elif casilla == "P":
            puntos += 10
            tablero[fila_actual][columna_actual] = "."
            print("Encontraste una pista escrita: 'Tú elegiste este lugar.' (+10 puntos)")

        elif casilla == "S":
            print("¡Llegaste a la salida 'S'! Frente a ti hay un espejo.")
            break

    if pasos <= 12:
        puntos += 5
        print("Cruzaste rápido y con decisión. (+5 puntos extra)")

    return True, vidas, puntos


def etapa3_misterio(vidas, puntos):
    """Etapa 3: enfrentar el misterio del espejo y tomar la decisión final.

    Parámetros: vidas (int), puntos (int).
    Regresa: clave del final ('secreto', 'escape' o 'atrapado').
    """
    print("\n--- ETAPA 3: EL MISTERIO ---")
    esperar_segundos(1)
    print("El espejo muestra tu reflejo moviéndose solo y una voz pregunta: '¿Quién eres?'")
    print("1. Intentar recordar quién eres")
    print("2. Mentirle a la voz")
    print("3. Romper el espejo y huir")

    decision = pedir_opcion("¿Qué haces? (1, 2 o 3): ", ["1", "2", "3"])
    final_obtenido = determinar_final(decision, vidas, puntos)
    return final_obtenido


def determinar_final(decision, vidas, puntos):
    """Evalúa qué final corresponde según la decisión, puntos y vidas.

    Parámetros: decision (str), vidas (int), puntos (int).
    Regresa: 'secreto', 'escape' o 'atrapado'.
    """
    if decision == "2":
        return "atrapado"
    elif decision == "1" and puntos >= 25:
        return "secreto"
    elif decision == "3" and vidas > 1:
        return "escape"
    else:
        return "atrapado"


def mostrar_final(final_obtenido, puntos):
    """Muestra el desenlace de la historia y el puntaje final.

    Parámetros: final_obtenido (str), puntos (int).
    Regresa: True si ganó la partida, False si perdió.
    """
    print("\n" + "=" * 36)
    print("           FINAL DE LA HISTORIA")
    print("=" * 36)

    if final_obtenido == "secreto":
        print("FINAL SECRETO: Recuperas la memoria. Tú diseñaste la habitación 13.")
        print("La voz dice: 'Por fin despertaste.'")
        gano = True
    elif final_obtenido == "escape":
        print("FINAL ESCAPE: Rompes el espejo y corres hacia la luz.")
        print("Una voz susurra: 'Esto apenas comienza...'")
        gano = True
    else:
        print("FINAL ATRAPADO: La habitación 13 se cierra y pierdes el rastro.")
        print("Inténtalo de nuevo para descubrir otro desenlace.")
        gano = False

    print(f"Puntaje final: {puntos}")
    return gano



# Flujo principal del juego

def jugar_una_partida():
    """Ejecuta una partida completa de principio a fin.

    No recibe parámetros.
    Regresa: True si el jugador ganó, False si perdió.
    """
    vidas = 3
    puntos = 0

    mostrar_reglas()

    salio_habitacion, puntos = etapa1_habitacion(puntos)
    if not salio_habitacion:
        print("DERROTA: No lograste salir de la habitación.")
        return False

    sobrevivio_pasillo, vidas, puntos = etapa2_pasillo(vidas, puntos)
    if not sobrevivio_pasillo:
        print("DERROTA: Las trampas del pasillo te detuvieron.")
        return False

    final_obtenido = etapa3_misterio(vidas, puntos)
    gano = mostrar_final(final_obtenido, puntos)
    return gano


def main():
    """Función principal que controla las partidas y la opción de volver a jugar."""
    partidas_jugadas = 0
    partidas_ganadas = 0

    while True:
        gano = jugar_una_partida()
        partidas_jugadas += 1

        if gano:
            partidas_ganadas += 1

        print(f"\nResumen: {partidas_ganadas} ganadas de {partidas_jugadas} partidas jugadas.")
        jugar_otra = pedir_opcion("¿Quieres jugar otra vez? (s/n): ", ["s", "n"])

        if jugar_otra == "n":
            print("¡Gracias por jugar La habitación 13!")
            break


if __name__ == "__main__":
    main()