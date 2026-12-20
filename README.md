# Órdenes sin etiquetas

**Johan Bedoya · Catedral Research**  
Investigación independiente · Matemáticas discretas  
Versión 0.1.0 · ejemplo reproducible

Me interesa saber qué información de un sistema de relaciones se conserva al eliminar los nombres de sus elementos. En este repositorio estudio un caso matemático concreto: cómo se reparte la probabilidad entre las versiones etiquetadas de una misma relación de orden, cuando la ley es intercambiable.

*English abstract:* This standalone Python example enumerates the orbits of finite strict partial orders under permutations, counts stabilizers, and illustrates the probability split under exchangeability using exact rational arithmetic.

## Planteamiento matemático

Sea $A$ una relación de orden estricto sobre $n$ elementos. Permuto las etiquetas mediante el grupo simétrico $S_n$. Denoto por $[A]$ la órbita, por $\operatorname{Aut}(A)$ su estabilizador y por $q([A])$ la masa de probabilidad de esa órbita.

Por el teorema clásico de órbita-estabilizador:

$$
|[A]|=\frac{n!}{|\operatorname{Aut}(A)|}.
$$

Si supongo una ley intercambiable (invariante bajo todas las permutaciones), cada miembro de la órbita tiene la misma masa $\nu(A)$. Por tanto,

$$
\nu(A)=\frac{q([A])}{|[A]|}=q([A])\frac{|\operatorname{Aut}(A)|}{n!}.
$$

La hipótesis de intercambiabilidad es esencial. No es un resultado nuevo de teoría de grupos; utilizo una identidad clásica para razonar sobre órdenes sin etiquetas.

## Ejemplo exacto

Un suceso precede a otros dos incomparables:

```text
    1
   / \
  2   3
```

Hay seis permutaciones y tres órdenes etiquetados diferentes. Cada uno tiene dos preimágenes. Si la forma concentra 3/5 de la probabilidad total, cada orden etiquetado pesa 1/5. El programa comprueba también cadenas, anticadenas y un diamante de cuatro elementos.

## Reproducción

Solo necesito Python 3 (sin bibliotecas externas):

```bash
python3 ordenes.py
python3 -m unittest -v
```

El primer comando obtiene tres órdenes con masa exacta 1/5. El segundo comprueba nueve casos, incluidos invariancia por reetiquetado, conservación de masa y rechazo de relaciones no transitivas.

La entrada de las funciones representa la relación **transitiva completa**, no solo las aristas de un diagrama de Hasse. La enumeración está limitada a siete elementos por su coste factorial.

## Archivos

- `ordenes.py`: enumerador exhaustivo y cálculo de probabilidades racionales.
- `test_ordenes.py`: pruebas automatizadas de los casos matemáticos seleccionados.

## Límites

Este ejercicio no recupera coordenadas, escalas, distancias, geometría lorentziana ni una distribución etiquetada sin intercambiabilidad. No constituye una prueba de reconstrucción causal general. Comprobé el ejemplo mediante pruebas locales; no dispone de revisión por pares ni de validación externa.

## Trabajo previo

- L. Bombelli (2000), [Statistical Lorentzian geometry and the closeness of Lorentzian manifolds](https://arxiv.org/abs/gr-qc/0002053).
- S. Janson (2011), [Poset limits and exchangeable random posets](https://doi.org/10.1007/s00493-011-2591-x).
- M. Braun (2026), [Spacetime reconstruction by order and number](https://doi.org/10.1088/1361-6382/ae456c).

Distingo este lema finito elemental de los teoremas de reconstrucción geométrica, que exigen sus propias hipótesis. No atribuyo a esta demostración una novedad que no he establecido.

[Criterios de investigación y uso de herramientas](https://johanska.github.io/metodo.html).

## Contacto

Johan Bedoya · [secu.quan@gmail.com](mailto:secu.quan@gmail.com)

## Licencia

[MIT](LICENSE) para los archivos de este repositorio (código, documentación asociada y resultados generados del ejemplo). Esta licencia no se extiende a manuscritos, modelos, software o datos originales no incluidos, ni modifica las licencias de mis otras publicaciones.

[Más publicaciones en Zenodo](https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Bedoya%2C%20Johan%22&l=list&p=1&s=10&sort=bestmatch).
