# Fase 5 - Evaluación Final POA
# Problema 1: Compromiso de clientes
# Estudiante: Sagrario Cacais Ducara
# Grupo: 213022-971

# Matriz: [ID del cliente, duración de la sesión en segundos, número de clics]
sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 5],
    ["C003", 120, 2],
    ["C004", 150, 6],
    ["C005", 200, 9],
    ["C006", 60, 3]
]


def clasificar_compromiso(duracion, clics):
    """Clasifica el compromiso de una sesión según su duración y sus clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """Recorre las sesiones y muestra el ID del cliente y su clasificación."""
    print("\n========== INFORME DE COMPROMISO DE CLIENTES ==========")
    print("{:<12} {:<18} {:<12} {}".format(
        "ID CLIENTE", "DURACIÓN (s)", "CLICS", "COMPROMISO"
    ))
    print("-" * 58)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_compromiso(duracion, clics)

        print("{:<12} {:<18} {:<12} {}".format(
            id_cliente, duracion, clics, nivel
        ))


if __name__ == "__main__":
    generar_informe(sesiones)
