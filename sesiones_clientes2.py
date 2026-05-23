'''
Problema 1: Una matriz almacena datos de sesiones de clientes con el formato: [ID Cliente, Duración (segundos), Eventos Clics].
Se necesita una herramienta para evaluar el nivel de compromiso de cada sesión.
Requisitos de Desarrollo:
-
Datos Iniciales: Una matriz con al menos 5 filas de datos.
-
Módulos: Se requiere un módulo (función) para calcular la clasificación de compromiso de una sesión basándose en su duración y clics.
-
Lógica de Negocio:
✓
Clasificar como "Alto" (si Duración > 180s y Clics > 8).

✓
Clasificar como "Bajo" (si Duración < 60s o Clics < 3).
✓
Clasificar como "Medio" en todos los demás casos.
-
Salida: Generar un informe listando el ID del cliente y su clasificación final.
'''

sesiones = []

for i in range(5):

    print("Ingrese los datos de la sesión", i + 1)

    while True:

        id_cliente = int(input("Ingrese el ID del cliente: "))

        repetido = False

        for sesion in sesiones:
            if sesion[0] == id_cliente:
                repetido = True
        if repetido:
            print("Error: el ID ya existe. Ingrese otro.")
        else:
            break

    duracion = int(input("Ingrese la duración de la sesión en segundos: "))
    clics = int(input("Ingrese la cantidad de clics: "))

    sesiones.append([id_cliente, duracion, clics])

    print()


def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


print("----- INFORME FINAL -----")

for sesion in sesiones:


    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("ID Cliente:", id_cliente,
          "- Clasificación:", clasificacion)