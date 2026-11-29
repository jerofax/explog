<p align="center">
  <img src="assets/banner.svg" alt="Una malla triangulada en la que la curvatura empieza concentrada en unos pocos vértices y se redistribuye sin que cambie la suma total" width="100%">
</p>

<h1 align="center">Explog</h1>
<p align="center"><em>Matemáticas experimentales: hacer preguntas, programar el experimento y mirar qué pasa.</em></p>

<p align="center">
  <img src="https://img.shields.io/badge/estado-en%20curso-8b5cf6" alt="Estado: en curso">
  <a href="https://jerofax.github.io/explog/"><img src="https://img.shields.io/badge/p%C3%A1gina-jerofax.github.io%2Fexplog-22c55e" alt="Página: jerofax.github.io/explog"></a>
  <img src="https://img.shields.io/badge/python-numpy%20%C2%B7%20scipy%20%C2%B7%20matplotlib-1f2328" alt="Python: numpy, scipy, matplotlib">
  <img src="https://img.shields.io/badge/licencia-MIT-1f2328" alt="Licencia MIT">
</p>

Este repositorio reúne lo que hago en el curso de posgrado de **Matemáticas Experimentales**. La idea de fondo es la de la disciplina: usar la computadora como laboratorio, plantear una pregunta concreta, diseñar el experimento que la ataca y dejar que los datos sugieran (o tumben) conjeturas.

Hay una carpeta por tema. Cada entrega es una **página de divulgación o una presentación en HTML**, hecha con una [plantilla](plantilla/) común, y se puede ver en línea en **[jerofax.github.io/explog](https://jerofax.github.io/explog/)**. Los dos temas de geometría están conectados por la curvatura: Gauss-Bonnet discreto mide la curvatura de Gauss de una malla, y la teoría geométrica de las burbujas explica por qué las películas de jabón tienen curvatura media constante.

---

## Estado

> **En curso.** El teorema de Erdős–Kac está terminado. La exposición sobre la teoría geométrica de las burbujas tiene las diapositivas listas y le faltan las fotos de los experimentos. Gauss-Bonnet discreto sigue en planeación.

| Tema | Carpeta | Pregunta central | Estado |
|---|---|---|---|
| Teorema de Erdős–Kac | [`erdos-kac/`](erdos-kac/) · [guía](https://jerofax.github.io/explog/erdos-kac/) | ¿Cuántos factores primos distintos tiene un número típico, y cómo se distribuye esa cantidad? | Terminado |
| Gauss-Bonnet discreto | [`gauss-bonnet-discreto/`](gauss-bonnet-discreto/) | ¿El defecto angular por unidad de área aproxima la curvatura de Gauss al refinar la malla? | Planeación |
| Teoría geométrica de las burbujas | [`burbujas/`](burbujas/) · [presentación](https://jerofax.github.io/explog/burbujas/) | ¿Cuál es la superficie de menor área que se apoya en un borde, o que encierra y separa dos volúmenes? | En curso: faltan fotos |

## El hilo conductor

En una superficie triangulada cerrada, el **defecto angular** de un vértice es

$$
\delta(v) = 2\pi - \sum_{\text{ángulos en } v} \theta ,
$$

y la versión discreta del teorema de **Gauss-Bonnet** dice que

$$
\sum_{v} \delta(v) = 2\pi\,\chi ,
$$

donde $\chi$ es la característica de Euler. Ese total depende solo de la topología: la curvatura se puede mover de un vértice a otro, pero no se crea ni se destruye. Es lo que intenta mostrar el banner.

La otra curvatura que aparece en el repositorio es la **curvatura media** $H = (\kappa_1 + \kappa_2)/2$. Una película de jabón minimiza el área, y la primera variación del área,

$$
\frac{d}{dt}\Big|_{t=0} \text{Área}(\Sigma_t) = -2\int_\Sigma H\,\varphi\,dA ,
$$

dice que sin aire encerrado $H = 0$ y con aire encerrado $H$ es constante, igual a $\Delta p / 4\gamma$. Probar que el mínimo existe cuando la película tiene aristas y puntos singulares obligó a inventar la **teoría geométrica de la medida**. Ese es el tema de [`burbujas/`](burbujas/).

## Estructura del repositorio

```text
explog/
├── erdos-kac/
│   ├── README.md          # pregunta, archivos y cómo reconstruir la guía
│   ├── index.html         # la guía (la publica GitHub Pages)
│   ├── Teorema-Erdos-Kac.html   # la misma guía en un solo archivo
│   ├── fuente.html, datos.json, generar_datos.py, construir.py
│   └── notebooks/Erdos_Kac.ipynb
├── gauss-bonnet-discreto/
│   ├── README.md
│   ├── src/
│   └── notebooks/
├── burbujas/
│   ├── README.md          # la historia, los experimentos y cómo presentar
│   ├── index.html         # las diapositivas (las publica GitHub Pages)
│   ├── Teoria-Geometrica-Burbujas.html   # las mismas diapositivas en un solo archivo
│   ├── dibujos.py         # genera los dibujos SVG
│   └── img/               # retratos y fotos de los experimentos
├── plantilla/             # identidad visual común: core/, bases, catálogo, herramientas
├── index.html             # portada de jerofax.github.io/explog
├── assets/banner.svg
├── requirements.txt
└── LICENSE
```

## Cómo usarlo

Para **leer** las entregas no hace falta instalar nada: están en [jerofax.github.io/explog](https://jerofax.github.io/explog/), y cada tema trae además un `.html` único que se abre sin internet.

Para **correr** los experimentos:

```bash
git clone https://github.com/jerofax/explog.git
cd explog
python -m venv .venv
source .venv/bin/activate   # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Cada carpeta tiene sus notebooks, que se pueden abrir con Jupyter o directamente en Google Colab. Para reconstruir una guía, mira el README de su carpeta.

## Referencias

- Erdős, P. y Kac, M. (1940). *The Gaussian law of errors in the theory of additive number theoretic functions*. **American Journal of Mathematics**, 62, 738–742. [doi:10.2307/2371483](https://doi.org/10.2307/2371483)
- Granville, A. y Soundararajan, K. (2007). *Sieving and the Erdős–Kac theorem*. En *Equidistribution in Number Theory, An Introduction*, Springer, 15–27. [arXiv:math/0606039](https://arxiv.org/abs/math/0606039)
- Hutchings, M., Morgan, F., Ritoré, M. y Ros, A. (2002). *Proof of the double bubble conjecture*. **Annals of Mathematics** 155.
- Morgan, F. (2016). *Geometric Measure Theory: A Beginner's Guide*, 5.ª ed. Academic Press.
- [COMPLETAR: referencia(s) para Gauss-Bonnet discreto]

Cada carpeta tiene sus referencias específicas.

## Licencia

[MIT](LICENSE). Los retratos de `burbujas/img/` conservan su licencia de Wikimedia Commons, indicada en el README de la carpeta.

---

<p align="center">Hecho por <a href="https://github.com/jerofax">Jerónimo Restrepo</a> · <a href="https://jerofax.github.io">jerofax.github.io</a></p>
