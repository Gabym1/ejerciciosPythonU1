partidas = [
("Aby", "Bosque", 120),
("Sayuri", "Desierto", 90),
("Liz", "Ciudad", 150),
("Vicente", "Bosque", 200),
("Omar", "Ciudad", 110)
]

puntos_por_jugador = {}
mapas_jugados = set()
puntos_por_mapa = {}
contador_partidas = {}

for registro in partidas:
    nombre_jugador = registro[0]
    mapa = registro[1]
    puntos = registro[2]

    mapas_jugados.add(mapa)

    # total de puntos por jugador
    if nombre_jugador in puntos_por_jugador:
        puntos_por_jugador[nombre_jugador] += puntos
        contador_partidas[nombre_jugador] += 1
    else:
        puntos_por_jugador[nombre_jugador] = puntos
        contador_partidas[nombre_jugador] = 1

    # puntos por mapa
    if mapa in puntos_por_mapa:
        puntos_por_mapa[mapa] += puntos
    else:
        puntos_por_mapa[mapa] = puntos


promedio_por_jugador = {}

for jugador in puntos_por_jugador:
    promedio_por_jugador[jugador] = puntos_por_jugador[jugador] / contador_partidas[jugador]


mapa_mayor_puntaje = max(puntos_por_mapa, key=puntos_por_mapa.get)


print("Total de puntos por jugador:", puntos_por_jugador)
print("Mapas jugados:", mapas_jugados)
print("Promedio de puntos por jugador:", promedio_por_jugador)
print("Mapa con mayor puntaje total:", mapa_mayor_puntaje)
