# Introducción a la teoría geométrica de las burbujas (medida)

> **Estado:** en curso. Las diapositivas están completas; faltan las fotos de los experimentos.

**[Ver la presentación](https://jerofax.github.io/explog/burbujas/)** · [descargar el archivo único](Teoria-Geometrica-Burbujas.html) (funciona sin internet)

## La pregunta

Una película de jabón tiene tensión superficial $\gamma$ en sus dos caras, así que su energía es

$$
E = 2\gamma \cdot \text{Área}.
$$

Minimizar la energía es minimizar el área, y la física se vuelve geometría:

> **Si tengo un borde, una curva cerrada en el espacio, ¿cuál es la superficie de menor área que se apoya en ese borde?** (Lagrange, 1760)

Plateau (1873) respondió con jabón y describió leyes que se cumplen siempre: las láminas se juntan de a tres a 120°, y esas curvas de a cuatro a $\arccos(-1/3) \approx 109.47^\circ$. No pudo probar por qué. Esta exposición cuenta cómo esas observaciones se volvieron teoremas, y la teoría que hubo que inventar para lograrlo: la **teoría geométrica de la medida**.

## La historia, en las cinco etapas de Kuhn

| Etapa | Qué pasa | Resultado clave |
|---|---|---|
| Periodo preparadigmático | Cálculo de variaciones, curvatura media, leyes de Plateau | $\Delta p = 4\gamma H$; la burbuja es esférica (Alexandrov, 1958) |
| Ciencia normal | Superficies suaves, imagen de un disco | Douglas (1931) y Radó (1930) resuelven el problema de Plateau |
| Anomalía y crisis | Singularidades, topología impuesta, solo dimensión 2 | El límite de superficies suaves puede no ser suave |
| Revolución | Hausdorff, De Giorgi, Federer y Fleming | Compacidad: el mínimo siempre existe |
| Nueva ciencia normal | Taylor (1976) y la doble burbuja | La doble burbuja estándar es óptima (Hutchings, Morgan, Ritoré y Ros, 2002) |

El cierre es el teorema de la doble burbuja: la forma de menor área que encierra y separa dos volúmenes son tres casquetes esféricos que se juntan a 120°, con

$$
\frac{1}{r_3} = \frac{1}{r_1} - \frac{1}{r_2}.
$$

## Experimentos en vivo

Durante la exposición se hacen con agua jabonosa y marcos de alambre:

1. Aros circular, cuadrado y triangular: la película plana y la burbuja que sale esférica.
2. Marcos de cubo y de tetraedro: las leyes de Plateau.
3. Dos aros coaxiales: el catenoide, y la separación en la que se revienta.
4. Alambre con el borde de una banda de Möbius: una película de una sola cara.
5. Dobles burbujas iguales y distintas: la pared plana y la pared abombada.

## Archivos

| Archivo | Qué es |
|---|---|
| `index.html` | Las 29 diapositivas, enlazadas a la [plantilla](../plantilla/). Es la que publica GitHub Pages. |
| `Teoria-Geometrica-Burbujas.html` | Las mismas diapositivas en un solo archivo, con fuentes, fórmulas y retratos adentro. |
| `dibujos.py` | Genera los 11 dibujos SVG y los inserta en `index.html`. |
| `img/` | Retratos de la línea de tiempo y, cuando estén, las fotos de los experimentos. |

## Cómo presentar

Abre `Teoria-Geometrica-Burbujas.html` en Chrome o Edge.

| Tecla | Acción |
|---|---|
| `O` | Vista del orador: diapositiva actual, siguiente, notas y cronómetro |
| `F` | Pantalla completa |
| `→` / `←` | Avanzar y retroceder paso por paso |
| `H` | Todas las teclas |

Con proyector, pon la pantalla en modo extender, deja la vista del orador en el portátil y la presentación en el proyector.

## Pendiente: fotos de los experimentos

Mientras falten, cada diapositiva muestra un recuadro punteado con el nombre del archivo.

| Diapositiva | Archivo |
|---|---|
| 9 · Leyes de Plateau | `img/cubo.jpg`, `img/tetraedro.jpg` |
| 25 · El teorema de la doble burbuja | `img/doble-burbuja.jpg` |
| 27 · Historia y lo que sigue abierto | `img/triple-burbuja.jpg` |

Para regenerar el archivo único, desde la raíz del repositorio:

```bash
python plantilla/herramientas/exportar.py burbujas -o burbujas/Teoria-Geometrica-Burbujas.html
```

Si se cambia un dibujo en `dibujos.py`, correr antes `python burbujas/dibujos.py`.

Retratos: Wikimedia Commons. Bernoulli, Euler y Douglas: dominio público. Lagrange: CC0. Plateau: Albert Callisto, CC BY-SA 4.0.

## Referencias

- Plateau, J. (1873). *Statique expérimentale et théorique des liquides soumis aux seules forces moléculaires*. Gauthier-Villars.
- Douglas, J. (1931). Solution of the problem of Plateau. *Transactions of the AMS* 33.
- Radó, T. (1930). On Plateau's problem. *Annals of Mathematics* 31.
- De Giorgi, E. (1958). Sulla proprietà isoperimetrica dell'ipersfera. *Atti della Accademia Nazionale dei Lincei*.
- Federer, H. y Fleming, W. H. (1960). Normal and integral currents. *Annals of Mathematics* 72.
- Taylor, J. E. (1976). The structure of singularities in soap-bubble-like and soap-film-like minimal surfaces. *Annals of Mathematics* 103.
- Foisy, J. et al. (1993). The standard double soap bubble in $\mathbb{R}^2$ uniquely minimizes perimeter. *Pacific Journal of Mathematics* 159.
- Hass, J., Hutchings, M. y Schlafly, R. (1995). The double bubble conjecture. *Electronic Research Announcements of the AMS* 1.
- Hutchings, M., Morgan, F., Ritoré, M. y Ros, A. (2002). Proof of the double bubble conjecture. *Annals of Mathematics* 155.
- Milman, E. y Neeman, J. (2022). The structure of isoperimetric bubbles on $\mathbb{R}^n$ and $\mathbb{S}^n$. arXiv:2205.09102.
- Kuhn, T. S. (1962). *The Structure of Scientific Revolutions*. University of Chicago Press.
- Morgan, F. (2016). *Geometric Measure Theory: A Beginner's Guide*, 5.ª ed. Academic Press.
