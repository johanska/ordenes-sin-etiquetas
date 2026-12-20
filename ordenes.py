"""Enumeración exacta de relabelings de órdenes estrictos finitos.

Ejemplo didáctico independiente; no usa el código de investigación original.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations

def validar(n, relacion):
    """Comprueba irreflexividad, transitividad y dominio de las etiquetas."""
    if type(n) is not int or not 1 <= n <= 7:
        raise ValueError("Se requiere 1 <= n <= 7 (enumeración factorial).")
    pares = frozenset(relacion)
    if any(type(a) is not int or type(b) is not int or
           not 1 <= a <= n or not 1 <= b <= n or a == b for a,b in pares):
        raise ValueError("Relación fuera de dominio o reflexiva.")
    if any((a,d) not in pares for a,b in pares for c,d in pares if b == c):
        raise ValueError("La relación debe ser transitiva (no solo aristas de Hasse).")
    return pares

def formas(n=3, relacion=((1,2),(1,3))):
    """Cada clave es un orden etiquetado, cada valor cuenta las permutaciones."""
    pares = validar(n, relacion)
    return Counter(frozenset((p[a-1], p[b-1]) for a,b in pares)
                   for p in permutations(range(1,n+1)))

def distribucion(n, relacion, masa=Fraction(1)):
    """Masa de la órbita repartida uniformemente bajo intercambiabilidad."""
    masa = Fraction(masa)
    if not 0 <= masa <= 1:
        raise ValueError("La masa de la clase debe estar entre 0 y 1.")
    orbitas = formas(n, relacion)
    total = sum(orbitas.values())
    return {r: masa*k/total for r,k in orbitas.items()}

if __name__ == '__main__':
    ejemplo = ((1,2),(1,3))
    matrices = formas(3, ejemplo)
    probabilidades = distribucion(3, ejemplo, Fraction(3,5))
    assert len(matrices) == 3 and sum(matrices.values()) == 6
    for matriz, n in matrices.items():
        probabilidad = probabilidades[matriz]
        assert n == 2 and probabilidad == Fraction(1,5)
        print(sorted(matriz), probabilidad)
    assert sum(probabilidades.values()) == Fraction(3,5)
