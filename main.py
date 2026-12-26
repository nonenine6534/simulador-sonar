"""Simulador de sonar: Simula ecos sonar y estima distancia por tiempo de retorno."""
import math

def calcular(a, b):
    """Cálculo central del proyecto con datos de ejemplo verificables."""
    distancia = math.hypot(a, b)
    porcentaje = (a / (a + b) * 100) if (a + b) else 0
    return {"distancia": round(distancia, 2), "porcentaje": round(porcentaje, 1),
            "nivel": "alto" if distancia > 47 else "normal"}

def evaluar(valor):
    if valor >= 80: return "excelente"
    if valor >= 50: return "aceptable"
    return "revisar"

if __name__ == "__main__":
    for a, b in [(30, 40), (6, 8), (12, 5)]:
        r = calcular(a, b)
        print(a, b, r, evaluar(r["porcentaje"]))
