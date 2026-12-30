from main import (clasificar, distancia_desde_eco, eco_mas_cercano,
                  tiempo_desde_distancia)


def test_distancia_y_tiempo_son_inversos():
    assert distancia_desde_eco(2.0) == 1500.0  # 1500 * 2 / 2
    assert distancia_desde_eco(0) == 0
    assert tiempo_desde_distancia(1500.0) == 2.0
    assert distancia_desde_eco(tiempo_desde_distancia(750.0)) == 750.0


def test_clasificar_y_mas_cercano():
    assert clasificar(30) == "muy cerca"
    assert clasificar(300) == "cerca"
    assert clasificar(6000) == "lejos"
    assert eco_mas_cercano([("Lejos", 8.0), ("Cerca", 0.4)]) == ("Cerca", 300.0)
    assert eco_mas_cercano([]) is None


def test_validacion():
    for llamada in (lambda: distancia_desde_eco(-1),
                    lambda: distancia_desde_eco(1, velocidad=0),
                    lambda: tiempo_desde_distancia(-5)):
        try:
            llamada()
            assert False
        except ValueError:
            pass


if __name__ == "__main__":
    test_distancia_y_tiempo_son_inversos()
    test_clasificar_y_mas_cercano()
    test_validacion()
    print("OK 3 pruebas")
