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

# [ID Cliente, Duración en segundos, Número de clics]

sesiones = [
    [1, 200, 10],
    [2, 50, 1],
    [3, 300, 5],
    [4, 90, 2],
    [5, 180, 9]
]

def clasificar_compromiso(duracion, clics):


    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"



for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]

    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)


    print("ID Cliente:", id_cliente,
          "- Clasificación:", clasificacion)