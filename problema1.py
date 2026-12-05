"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 1: Clasificación del nivel de compromiso de sesiones de clientes

Cada fila de la matriz contiene:
[ID del cliente, duración de la sesión en segundos, número de clics]
"""


def clasificar_compromiso(duracion, clics):
    """
    Determina el nivel de compromiso de una sesión.

    Alto : duración > 180 segundos Y clics > 8.
    Bajo : duración < 60 segundos O clics < 3.
    Medio: cualquier otro caso.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """
    Recorre la matriz de sesiones, clasifica cada una y muestra el informe
    con el ID del cliente y su clasificación final.
    """
    print("=" * 48)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 48)
    print(f'{"ID CLIENTE":<15}{"CLASIFICACIÓN":<20}')
    print("-" * 48)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{nivel:<20}")

    print("=" * 48)


def main():
    # Matriz inicial: [ID del cliente, duración (s), clics]
    sesiones = [
        ["C001", 240, 12],   # Alto
        ["C002", 45, 5],     # Bajo (por duración)
        ["C003", 120, 6],    # Medio
        ["C004", 200, 4],    # Medio
        ["C005", 50, 2],     # Bajo (duración y clics)
        ["C006", 180, 9],    # Medio (límite: duración = 180)
        ["C007", 181, 9],    # Alto (límite superior)
        ["C008", 60, 3],     # Medio (límites: 60 s y 3 clics)
        ["C009", 200, 2],    # Bajo (solo por clics, aunque dure mucho)
        ["C010", 30, 15],    # Bajo (solo por duración, aunque tenga muchos clics)
    ]

    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
