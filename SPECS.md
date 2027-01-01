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
- **Todas las páginas escritas de antemano**: cada palabra y cada página de conjugación, modo y
  tiempo tiene su página completa, que los buscadores leen como cualquier otra.
- **Las categorías abreviadas como en papel**: s. m., s. f., adj., v. tr., v. prnl., loc. adv.…
- **El femenino tras la palabra** (gato, gata) y **un plural irregular** (pl.), como los da un
  diccionario de papel; un plural que solo añade s o es no se dice.

### Pronunciación

- **Todas las variedades**: cada transcripción con la suya (seseante, no seseante, yeísta, no
  yeísta, sheísta, zheísta…), las dos primeras en la línea de la palabra y las demás debajo.
- **Todas las grabaciones**, cada una con su variedad o su lugar (Colombia, España…), y las de
  Lingua Libre que el Wikcionario no enlaza: la de su locutor más prolífico para cada palabra que
  no tiene ninguna, unas 9.000 palabras más.
- **La silabación y la acentuación** bajo la palabra: «ca-lle», llana, bisílaba; una monosílaba
  lo dice una sola vez.
- **Los homófonos**, enlazados, con los hablantes para quienes lo son («mallo (para hablantes
  yeístas)»), sin la propia palabra en otras mayúsculas.
- **Los parónimos**, las palabras que se confunden por sonar casi igual («tres»: gres, res, tras,
  tris), sin las formas de la propia palabra («ojos» para ojo).

### Búsqueda

- **Sin acentos, mayúsculas ni eñes**: «nino» encuentra niño.
- **Una forma lleva a su palabra**: «tengo» abre tener, «niñas» abre niña. Las formas de las
  tablas de conjugación que el Wikcionario no tiene como páginas llevan también a su verbo
  («cantamos», «tuviese»).
- **Las otras grafías que empiezan como lo escrito** llevan a su palabra: «marmó…» ofrece
  marmóreo, que lleva a marmolado.
- **Una sola grafía para las palabras que solo difieren en mayúsculas o separadores**, la de
  minúsculas.
- **Las palabras corrientes primero**, según su frecuencia en wordfreq; una locución, y una
  palabra en mayúsculas más rara que su gemela en minúsculas, se pesan por su artículo, pues
  wordfreq no conoce ni las unas ni las otras.
- **La palabra escrita entera primero**, por rara que sea.

### Conjugación

- **Una página por verbo, por modo y por tiempo**: /tener/conjugación/,
  /tener/conjugación/indicativo/, /tener/conjugación/indicativo/presente/, y un enlace
  «conjugación» en la línea del verbo.
- **Los tiempos en el orden de la Real Academia**, con el voseo y las dos formas del pretérito
  imperfecto de subjuntivo (tuviera o tuviese).
- **Los tiempos compuestos rehechos con haber y el participio**, comprobados verbo por verbo con
  las tablas del Wikcionario: un verbo en el que algo difiera guarda sus tablas tal cual.

### Etimología

- **La primera que da el Wikcionario**, en la línea de la palabra, como en papel.
- **Las palabras que cita, enlazadas**, cuando Diccio las tiene.

### Ejemplos

- **Todos los ejemplos, a la vista**, los ejemplos de uso antes que las citas, y ninguna cita de
  más de 500 caracteres.
- **Las comillas en el orden español**: la cita va entre « », las comillas que contiene pasan a “ ”
  y las de más adentro a ‘ ’; las que envuelven la cita entera se quitan, pues la página pone las
  suyas.
- **Las citas firmadas como en papel**: el autor y el año; un artículo sin firma, por su
  periódico.
- **No se pierde nada**: al pasar sobre la firma, una burbuja muestra la referencia completa, sin
  su ISBN.

### Enlaces y texto

- **Enlaces solo hacia las palabras de Diccio**, como un diccionario de papel solo remite a sus
  propias entradas: un sinónimo o una locución sin artículo queda escrito, en gris, sin enlace.
- **Los sinónimos y antónimos en su acepción**, donde el Wikcionario los agrupa al final.
- **Las locuciones, los refranes y las palabras relacionadas** al final de la entrada, en listas
  enteras.
- **Una vista previa al pasar el puntero** sobre una palabra enlazada: su lema, su categoría y su
  primera acepción; una forma o una grafía sin acentos muestra la de su palabra.
- **Las palabras vecinas**, arriba del artículo: solo palabras corrientes, sin locuciones ni la
  misma palabra con otras mayúsculas.
- **Las marcas en las palabras del Wikcionario**: coloquial, desusado, Argentina…, con todas sus
  regiones (Galicia, Castilla, Yucatán, País Vasco…) y «neologismo».
- **El campo de cada acepción**, como lo nombra el Wikcionario: medicina, náutica, botánica,
  derecho… No las listas a las que pertenece una palabra (meses, aves, plantas, ocupaciones…):
  «meses» ante «quinto mes del año» no dice nada que un diccionario de papel escribiría.

## Correcciones a la extracción de kaikki

- **Las formas de verbo sin marcar.** kaikki da «Gerundio de volar.» o «Participio de calzar.»
  como acepciones de una palabra: Diccio los trata como formas de su verbo.
- **Los códigos de plantilla.** kaikki deja entre las marcas códigos de las plantillas del
  Wikcionario («utci», «utsf», «umrep»): Diccio los quita.
- **Las marcas en inglés.** kaikki da las marcas en inglés (colloquial, outdated, Spain): Diccio
  les devuelve las palabras del Wikcionario.
- **Los campos en inglés.** kaikki da el campo de una acepción en inglés (medicine, nautical) y no
  como marca: Diccio lo escribe en español ante la definición.
- **La silabación, la acentuación, los homófonos y los parónimos**, que kaikki saca del cuadro de
  pronunciación, y que Diccio muestra.
- **Las comillas dobladas.** Una cita que ya lleva comillas quedaba con dos pares seguidos («
  «La ciudad…»): Diccio las ordena como pide la tipografía española.
