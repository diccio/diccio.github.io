<script lang="py">
import diccio

S = diccio.STATS
MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
# The Wiktionary's version, as Spanish writes a date: 1 de diciembre de 2026
VERSION = S["date"][8:].lstrip("0") + " de " + MONTHS[int(S["date"][5:7]) - 1] + " de " + S["date"][:4]
DESCRIPTION = "Diccio, un diccionario libre del español sin publicidad, hecho con el Wikcionario: de dónde vienen sus artículos, qué contiene, cómo corregirlos."
</script>

<svelte:head>
    <title>Acerca de · Diccio</title>
    <meta name="description" content={DESCRIPTION} />
    <meta property="og:description" content={DESCRIPTION} />
</svelte:head>

<div class="prose">
    <h1>Acerca de</h1>

    <h2>El diccionario</h2>
    <p>
        Diccio da de cada palabra lo que se espera de un diccionario de papel: su categoría y su
        género, su pronunciación, sus acepciones numeradas con sus ejemplos, sus sinónimos y
        antónimos, las locuciones y los refranes que forma y, para un verbo, su conjugación completa.
        Reúne {diccio.count(S.words)} palabras, {diccio.count(S.senses)} acepciones y
        {diccio.count(S.conjugations)} verbos conjugados; la búsqueda reconoce además
        {diccio.count(S.forms)} formas, como <i>tengo</i> o <i>niñas</i>, y lleva a su palabra. No
        hay publicidad, ni cuenta, ni nada que haga lenta la página.
    </p>

    <h2>De dónde vienen los artículos</h2>
    <p>
        Los artículos son los del <a href="https://es.wiktionary.org" target="_blank" rel="noopener">Wikcionario</a>,
        el diccionario libre que escriben miles de voluntarios desde 2004, en su versión del
        {VERSION}. Diccio los presenta de otro modo: solo el español, la definición primero, uno o dos
        ejemplos por acepción y la conjugación en su propia página.
    </p>

    <h2>Corregir un artículo</h2>
    <p>
        ¿Un error, una acepción que falta? Cada artículo enlaza con su página del Wikcionario, donde
        cualquiera puede corregirlo. La corrección sirve a todos sus lectores, y Diccio la recogerá en
        su próxima actualización.
    </p>

    <h2>Historia</h2>
    <p>
        Diccio es el hermano español de <a href="https://dico.forge.apps.education.fr" target="_blank" rel="noopener">Dico</a>,
        el diccionario libre del francés, y de <a href="https://endict.github.io" target="_blank" rel="noopener">EnDict</a>,
        el del inglés. Está desarrollado con el framework
        <a href="https://svelthon.dev" target="_blank" rel="noopener">Svelthon</a>.
    </p>

    <h2>Licencias</h2>
    <p>
        Los artículos del Wikcionario están bajo la licencia
        <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.es" target="_blank" rel="noopener">CC BY-SA 4.0</a>,
        como las frecuencias de palabras de
        <a href="https://github.com/rspeer/wordfreq" target="_blank" rel="noopener">wordfreq</a>, que
        ordenan la búsqueda. El código del sitio está bajo la
        <a href="https://github.com/diccio/diccio.github.io/blob/main/LICENSE" target="_blank" rel="noopener">licencia MIT</a>.
    </p>
</div>
