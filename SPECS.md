# Lo que Diccio añade a sus fuentes

Diccio parte de la extracción del Wikcionario hecha por [kaikki.org](https://kaikki.org)
(wiktextract). Repara lo que la extracción estropea y luego edita el Wikcionario como un
diccionario de papel. Este documento enumera esas mejoras; el README describe el formato de los
datos.

## Mejoras sobre el Wikcionario

### Entradas

- **Los nombres propios que caben en un diccionario.** Las personas y los lugares se dejan
  fuera, como en los diccionarios de papel; se quedan los demás nombres propios corrientes.
- **Las variantes llevan a su palabra.** Una palabra que el Wikcionario solo da como «Variante de
  …» envía a ella, y la página nombra lo que se escribió: «grax», variante de gracias.
- **Los gerundios y participios llevan a su verbo**: «volando» abre volar, aunque kaikki no los
  marque como formas. Una forma que también es palabra lo dice: «canto» es también una forma de
  cantar.

### Búsqueda

- **Sin acentos, mayúsculas ni eñes**: «nino» encuentra niño.
- **Una forma lleva a su palabra**: «tengo» abre tener, «niñas» abre niña. Las formas de las
  tablas de conjugación que el Wikcionario no tiene como páginas llevan también a su verbo
  («cantamos», «tuviese»).
- **Las palabras corrientes primero**, según su frecuencia en wordfreq.
- **La palabra escrita entera primero**, por rara que sea.

### Conjugación

- **Una página por verbo, por modo y por tiempo**: /tener/conjugación/,
  /tener/conjugación/indicativo/, /tener/conjugación/indicativo/presente/, y un enlace
  «conjugación» en la línea del verbo.
- **Los tiempos en el orden de la Real Academia**, con el voseo y las dos formas del pretérito
  imperfecto de subjuntivo (tuviera o tuviese).
- **Los tiempos compuestos rehechos con haber y el participio**, comprobados verbo por verbo con
  las tablas del Wikcionario: un verbo en el que algo difiera guarda sus tablas tal cual.

### Ejemplos

- **Dos ejemplos por acepción como mucho**, los ejemplos de uso antes que las citas, y ninguna
  cita de más de 500 caracteres.
- **Las citas firmadas como en papel**: el autor y el año; un artículo sin firma, por su
  periódico.
- **No se pierde nada**: al pasar sobre la firma, una burbuja muestra la referencia completa, sin
  su ISBN.

### Enlaces y texto

- **Enlaces solo hacia las palabras de Diccio**, como un diccionario de papel solo remite a sus
  propias entradas: un sinónimo o una locución sin artículo queda escrito, en gris, sin enlace.
- **Los sinónimos y antónimos en su acepción**, donde el Wikcionario los agrupa al final.
- **Las marcas en las palabras del Wikcionario**: coloquial, desusado, Argentina…

## Correcciones a la extracción de kaikki

- **Las formas de verbo sin marcar.** kaikki da «Gerundio de volar.» o «Participio de calzar.»
  como acepciones de una palabra: Diccio los trata como formas de su verbo.
- **Los códigos de plantilla.** kaikki deja entre las marcas códigos de las plantillas del
  Wikcionario («utci», «utsf», «umrep»): Diccio los quita.
- **Las marcas en inglés.** kaikki da las marcas en inglés (colloquial, outdated, Spain): Diccio
  les devuelve las palabras del Wikcionario.
