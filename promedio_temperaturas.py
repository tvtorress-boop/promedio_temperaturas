# Función para calcular el promedio de temperaturas por ciudad

def calcular_promedio_temperaturas(ciudades, semanas, dias, temperaturas):
    """
    Calcula el promedio de temperatura de cada ciudad en un período de semanas.

    Parámetros:
    - ciudades: lista con los nombres de las ciudades.
    - semanas: cantidad de semanas (int).
    - dias: cantidad de días de la semana (int).
    - temperaturas: lista tridimensional con datos de temperaturas organizados como:
        temperaturas[ciudad][semana][día]

    Retorna:
    - Un diccionario con el promedio de cada ciudad.
    """
    promedios = {}

    for i in range(len(ciudades)):
        suma_total = 0
        cantidad_datos = 0
        for s in range(semanas):
            for d in range(dias):
                suma_total += temperaturas[i][s][d]
                cantidad_datos += 1
        promedio = suma_total / cantidad_datos
        promedios[ciudades[i]] = round(promedio, 2)

    return promedios


# -----------------------------
# Datos de ejemplo (5 ciudades, 4 semanas, 7 días)
# -----------------------------

ciudades = ["Quito", "Guayaquil", "Cuenca", "Loja", "Manta"]
semanas = 4
dias = 7  # Lunes a Domingo

# temperaturas[ciudad][semana][día]
temperaturas = [
    [   # Quito
        [15, 16, 17, 18, 19, 20, 21],
        [14, 15, 16, 17, 18, 19, 20],
        [16, 17, 18, 19, 20, 21, 22],
        [15, 15, 16, 17, 18, 18, 19]
    ],
    [   # Guayaquil
        [28, 29, 30, 31, 32, 33, 34],
        [27, 28, 29, 30, 31, 32, 33],
        [29, 30, 31, 32, 33, 34, 35],
        [28, 29, 29, 30, 31, 32, 33]
    ],
    [   # Cuenca
        [12, 13, 14, 15, 16, 17, 18],
        [11, 12, 13, 14, 15, 16, 17],
        [13, 14, 15, 16, 17, 18, 19],
        [12, 13, 14, 15, 15, 16, 17]
    ],
    [   # Loja
        [14, 15, 16, 17, 18, 19, 20],
        [13, 14, 15, 16, 17, 18, 19],
        [15, 16, 17, 18, 19, 20, 21],
        [14, 15, 15, 16, 17, 18, 18]
    ],
    [   # Manta
        [25, 26, 27, 28, 29, 30, 31],
        [24, 25, 26, 27, 28, 29, 30],
        [26, 27, 28, 29, 30, 31, 32],
        [25, 26, 26, 27, 28, 29, 30]
    ]
]

# -----------------------------
# Ejecución de la función
# -----------------------------
resultado = calcular_promedio_temperaturas(ciudades, semanas, dias, temperaturas)

print("Promedio de temperaturas por ciudad (4 semanas):")
for ciudad, promedio in resultado.items():
    print(f"{ciudad}: {promedio} °C")
