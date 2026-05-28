# ==========================================
# FASE 5 - EVALUACION FINAL POA
# PROBLEMA 1
# ==========================================

# Matriz de sesiones
# [ID Cliente, Duracion en segundos, Clicks]

sesiones = [
    [101, 250, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 300, 15],
    [105, 70, 1]
]

# Funcion para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    # Clasificacion ALTO
    if duracion > 180 and clics > 8:
        return "Alto"

    # Clasificacion BAJO
    elif duracion < 60 or clics < 3:
        return "Bajo"

    # Clasificacion MEDIO
    else:
        return "Medio"


# Titulo del informe
print("===================================")
print(" INFORME DE COMPROMISO DE CLIENTES ")
print("===================================")

# Recorrer la matriz
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # Llamar la funcion
    clasificacion = clasificar_compromiso(duracion, clics)

    # Mostrar resultados
    print("ID Cliente:", id_cliente)
    print("Duracion:", duracion, "segundos")
    print("Clicks:", clics)
    print("Clasificacion:", clasificacion)
    print("-----------------------------------")