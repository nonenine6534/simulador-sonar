"""Simulador de sonar: distancia por tiempo de retorno del eco.

El sonido viaja hasta el objeto y vuelve, así que la distancia es
velocidad_del_sonido * tiempo / 2. En agua de mar se usan unos
1500 m/s como valor de práctica (varía con temperatura y salinidad).
Datos ficticios, modelo educativo.
"""
VELOCIDAD_SONIDO_AGUA = 1500.0  # m/s


def distancia_desde_eco(tiempo_segundos, velocidad=VELOCIDAD_SONIDO_AGUA):
    """Distancia en metros a partir del tiempo de ida y vuelta del eco."""
    if tiempo_segundos < 0:
        raise ValueError("el tiempo no puede ser negativo")
    if velocidad <= 0:
        raise ValueError("la velocidad del sonido debe ser positiva")
    return velocidad * tiempo_segundos / 2


def tiempo_desde_distancia(distancia_metros, velocidad=VELOCIDAD_SONIDO_AGUA):
    """Tiempo de eco esperado, en segundos, para una distancia dada."""
    if distancia_metros < 0:
        raise ValueError("la distancia no puede ser negativa")
    if velocidad <= 0:
        raise ValueError("la velocidad del sonido debe ser positiva")
    return 2 * distancia_metros / velocidad


def clasificar(distancia_metros):
    if distancia_metros < 100:
        return "muy cerca"
    if distancia_metros < 1000:
        return "cerca"
    return "lejos"


def eco_mas_cercano(ecos):
    """De una lista de (nombre, tiempo_segundos) devuelve el objeto más
    cercano como (nombre, distancia_metros), o None si no hay ecos."""
    if not ecos:
        return None
    nombre, tiempo = min(ecos, key=lambda e: e[1])
    return nombre, distancia_desde_eco(tiempo)


def demo():
    ecos = [("Fondo marino", 0.04), ("Banco de peces", 0.4),
            ("Buque cercano", 2.0), ("Costa", 8.0)]
    print("Ecos recibidos:")
    for nombre, tiempo in ecos:
        d = distancia_desde_eco(tiempo)
        print(f"- {nombre}: eco en {tiempo} s -> {d:.0f} m ({clasificar(d)})")
    nombre, d = eco_mas_cercano(ecos)
    print(f"Objeto más cercano: {nombre} a {d:.0f} m")
    return ecos


if __name__ == "__main__":
    demo()
