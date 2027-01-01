# [Diccio](https://diccio.github.io)

El diccionario libre del español, todas las palabras y todas las conjugaciones, según el
Wikcionario.

<div align="center">
    <img src="static/img/diccio-512.png" alt="Logo de Diccio" width="135"/>
</div>

El sitio está escrito en Python con [Svelthon](https://svelthon.dev), componentes Svelte escritos
en Python, y se sirve en archivos estáticos. Es el hermano español de
[Dico](https://dico.forge.apps.education.fr), el diccionario libre del francés, y de
[Dict](https://endict.github.io), el del inglés.

Lo que Diccio añade al Wikcionario y corrige en su extracción por kaikki se enumera en
[SPECS.md](SPECS.md).

## Lanzar el sitio

```sh
npm install
npm run dev       # http://localhost:5173
npm run build     # el sitio estático, en build/
npm run check     # comprueba que los archivos del diccionario concuerdan
```

## Los archivos del diccionario

El diccionario cabe en los archivos JSON comprimidos de `static/_/`, que el navegador lee cuando
los necesita. `i/` ordena las palabras por sus dos primeras letras, cada una con el número del
archivo de `a/` que contiene su artículo y su peso, que dice si es corriente según las
frecuencias de wordfreq. `a/` contiene los artículos, en orden alfabético: para cada palabra, sus
entradas, con su categoría (`p`), el femenino (`fe`), un plural que no solo añade s o es (`pl`),
sus pronunciaciones (`i`, una lista de [variedad, transcripción]), sus grabaciones en Wikimedia
Commons (`a`, [variedad o lugar, archivo]), su silabación (`sb`, [sílabas, acentuación,
longitud]), sus homófonos (`ho`, [palabra, los hablantes para quienes lo son]) y parónimos
(`pa`), la etimología (`e`, un texto, o una lista de
trozos en la que cada palabra enlazada es una lista: la palabra escrita y, si difiere, su
entrada), las acepciones (`s`) y, para un verbo, el número del archivo de `c/` que contiene su
conjugación (`c`). Cada acepción tiene su definición (`d`), sus marcas (`l`), sus ejemplos (`x`:
el texto, la fuente firmada como en papel, los pasajes en negrita y, si dice más, la referencia
completa que muestra la burbuja), sus sinónimos (`sy`) y antónimos (`an`); la entrada tiene
también los suyos, con las locuciones (`de`), los refranes (`pr`) y las palabras relacionadas
(`ap`). Una palabra sin artículo se pone en una lista propia, y el sitio la escribe sin enlace.
`f/` ordena por sus tres primeras letras las formas flexionadas y las variantes, cada una con su
palabra, un tercer campo a 1 marcando una variante. `c/` contiene las conjugaciones: los tiempos
simples, persona por persona (`t`), y `h` cuando haber y el participio dan los tiempos
compuestos, que `src/lib/conjugacion.py` rehace. `src/lib/stats.json` da los números de
palabras, formas, acepciones y verbos, la fecha de la versión del Wikcionario y la huella de los
archivos.

Los artículos vienen del Wikcionario, en su versión del 1 de diciembre de 2026, a través de la
extracción de [kaikki.org](https://kaikki.org/eswiktionary/). El sitio sirve los archivos tal
cual, bajo `/_/`.

## Licencias

Los datos del diccionario, sacados del Wikcionario y de wordfreq, están bajo la
[licencia CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es).

Desarrollado por [Florent Gallaire](https://f.gallai.re) en [GitHub](https://github.com/diccio/diccio.github.io) bajo [licencia MIT](LICENSE).
