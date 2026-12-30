# Simulador de sonar

Simula ecos sonar y estima distancia por tiempo de retorno. Proyecto educativo de práctica de Carlos Destrades (nonenine6534), con datos ficticios.

## Problema que resuelve

Un sonar no mide distancia directamente: mide **cuánto tarda el eco en volver**. Como el sonido va y regresa, la distancia es `velocidad × tiempo / 2` — olvidar el `/2` duplica el resultado, el error clásico. Este simulador aplica esa relación con la velocidad del sonido en agua de mar de práctica (1500 m/s), clasifica los ecos por cercanía y encuentra el objeto más cercano.

## Cómo ejecutarlo

```bash
python3 main.py
python3 test_main.py
```

Sin dependencias externas (solo biblioteca estándar de Python).

## Ejemplo

```text
Ecos recibidos:
- Fondo marino: eco en 0.04 s -> 30 m (muy cerca)
- Banco de peces: eco en 0.4 s -> 300 m (cerca)
- Buque cercano: eco en 2.0 s -> 1500 m (lejos)
- Costa: eco en 8.0 s -> 6000 m (lejos)
Objeto más cercano: Fondo marino a 30 m
```

## Mejora del 2026-12-30

- Distancia desde el tiempo de eco y su inversa (tiempo esperado para una distancia), con validación.
- Clasificación por cercanía y eco más cercano de una lista.
- `test_main.py` con 3 pruebas: ida y vuelta distancia/tiempo, clasificación y validación.
