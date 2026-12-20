# Erdős 600 · Cuaderno de investigación

## Selección · 20 de diciembre de 2026

Contrasté las 1221 entradas del [tablero](https://erdosproblemaday.com/board) con [teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) y [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/daa7111b30e488af33b96f5d0b11922a2a83d446/FormalConjectures/ErdosProblems). Los recuentos de Lean entre las dos instantáneas varían. Retuve 533 fichas sin solución en Lean indicada por ninguna y clasificadas en la base como abiertas o computables. Dejé aparte el 272 por [una propuesta de solución completa](https://aixiv.online/abs/2612.04826), el 1221 por [Korsky](https://arxiv.org/abs/2609.07196) y el 197 por [otra propuesta](https://itsdavis.com/solved-conjectures/results/erdos-197-two-set-permutations/). Se excluyeron los problemas 839 y 552, que ya cuentan con envíos de este autor.

Seleccionado el 600 por la posibilidad de relacionar las dos preguntas mediante una construcción local. [Ficha y estado abierto](https://erdosproblemaday.com/problem/600). [Ambas preguntas cuantificadas](https://github.com/google-deepmind/formal-conjectures/blob/daa7111b30e488af33b96f5d0b11922a2a83d446/FormalConjectures/ErdosProblems/600.lean). La página de Bloom excluye el acceso automático.

## Preguntas y fuentes

Para r entero fijo al menos 2, e(n,r) es el mínimo umbral de aristas que obliga a tener alguna arista en al menos r triángulos, entre grafos simples de n vértices cuyas aristas están todas en algún triángulo. ¿Tiende e(n,r+1)−e(n,r) a infinito? ¿Tiende e(n,r+1)/e(n,r) a 1?

- Erdős, [Some problems on finite and infinite graphs](https://www.renyi.hu/~p_erdos/1987-28.pdf), 1987, pp. 226–227.
- [Informe del 28 de julio](https://erdosproblemaday.com/report/600), tablas hasta n=10, duplicación total para r=2 y preguntas pendientes.
- [Ruzsa–Szemerédi y eliminación de triángulos](https://www.cambridge.org/core/books/abs/surveys-in-combinatorics-2013/graph-removal-lemmas/09C09AB33F6DC2EC895C460F6A31A353) dan F_r(n)=e(n,r)−1=o(n²). El ejemplo de Behrend da F_r(n)≥n² exp(−O(sqrt(log n))).
- Búsquedas por el número 600 y la notación de los dos límites en GitHub, arXiv, aiXiv, Zenodo y la web. No localicé una propuesta completa. En la búsqueda por técnica encontré [Fox y Zhao, lema 3.2](https://arxiv.org/abs/2104.11626), un antecedente de la extracción auxiliar, sin una respuesta a estos límites.

## Hipótesis de trabajo

Insertar aristas en el grafo original exige controlar los vecinos comunes de las no aristas. Pasé a variar n. Duplicar un vértice eleva la multiplicidad a lo sumo en uno. Duplicar varios puede sobrecargar algunas aristas, pero dos vecinos comunes deben haber sido elegidos simultáneamente. El coste esperado de reparar los conflictos es cuadrático en la fracción elegida. Para r=2 el coste desaparece.

La pérdida cuadrática sugiere acotar la variación de log(n²/F_r(n)) mediante el mínimo sobre m≤n de log(m²/F_r(m))+K log²(n/m). Ello debería obligar a que la suma de las raíces de las diferencias relativas ponderadas por 1/n diverja. Próximo paso: deducir una cota cuantitativa, comprobar sus extremos, y buscar una forma de pasar de muchos tamaños a todos.


## Resultado y revisión

La estimación cuadrática se demuestra en [la prueba principal](proof.md). La suma ponderada diverge para todo r fijo y se obtienen intervalos de longitud n^{1−o(1)} alrededor de centros cuya suma de recíprocos diverge. El salto es al menos n² exp(−O_r(√log n)) en esos intervalos. Para el cociente, la pérdida por eliminación de aristas se acota uniformemente por O(log r/r) cuando r crece.

La otra dirección se analiza en [la prueba de extracción](extraction.md). Un primer intento completaba hasta r páginas todos los pares mediante vértices privados. El segundo revisor detectó que esto añadiría del orden de r^(5/2)√log r aristas. La corrección adelgaza los pares independientemente con probabilidad r^(−3/4) antes de completar. La unión sobre patrones de borrado simultáneos sigue siendo viable. Se demuestra que en algunos grafos de tamaño comparable con el máximo, para r fijo suficientemente grande, se pierde al menos una fracción c log log r/r. Los ejemplos no se han probado extremales.

Dos subagentes de Codex recibieron por separado el encargo de refutar los argumentos. El primero comprobó la fórmula del umbral, la suma ponderada y la extensión a intervalos. Se precisó en qué grafo se miden las distancias entre triángulos y en qué partes de las mesetas coinciden las funciones del ejemplo. El segundo revisó el lema de incidencias y la nueva estimación del coste de completar triángulos. Ambos indicaron que no quedaban objeciones matemáticas. No hay revisión humana ni garantía de prioridad.

## Experimentos reproducibles

Desde esta carpeta ejecutar python -B check.py y python -B incidence.py con Python 3.10 o posterior. Los recuentos se dan en [README.md](README.md). La enumeración hasta siete vértices contrasta datos ya conocidos. Las 6136 duplicaciones parciales incluyen 2321 casos que necesitan reparación. Los ensayos de incidencia usan m=2r y semillas fijas para trabajar a escala pequeña. Son pruebas de funcionamiento del código y de los ejemplos, sin intervención en las demostraciones asintóticas.

## Bloqueo y próximo paso

El ejemplo de funciones de la sección 6 satisface incluso la comparación de duplicación sin pérdidas para r=2 y admite mesetas con salto cero. La suma divergente por sí sola tampoco controla todos los n. La extracción uniforme pierde una fracción que no desaparece con n para r fijo. Los dos límites planteados por Erdős siguen abiertos en este trabajo.

El siguiente paso concreto es determinar si un extremizador para F_{r+1} que fuerce una pérdida de extracción positiva admite una modificación con inserciones de aristas que recupere esa pérdida, empezando por r=2. En ese caso el grafo de intersección por arista de sus triángulos tiene grado máximo tres, por lo que se pueden buscar configuraciones locales con reconstrucción explícita. Los ejemplos de la segunda prueba son un control para distinguir lo que exige la extremalidad.
