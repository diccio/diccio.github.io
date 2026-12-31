<script lang="py">
import diccio
importjs Search from "#lib/Search.svelte"

DESCRIPTION = "El diccionario libre del español, todas las palabras y todas las conjugaciones, según el Wikcionario."
</script>

<svelte:head>
    <title>Diccio · El diccionario libre del español</title>
    <meta name="description" content={DESCRIPTION} />
    <meta property="og:title" content="Diccio" />
    <meta property="og:url" content="https://diccio.github.io" />
    <meta property="og:description" content={DESCRIPTION} />
</svelte:head>

<!-- The site says what it is in its own typography: as one of its entries -->
<section class="home" lang="es">
    <h1 class="lemma">
        <span class="headword">Diccio</span>
        <span class="phon">[ˈdik.sjo]</span>
        <span class="pos">s. m.</span>
        <span class="etymology">— Acortamiento de diccionario.</span>
    </h1>
    <p class="sense">
        <span class="label">coloquial</span> <a class="word" href={diccio.href("diccionario")}>Diccionario</a>.
        <span class="diamond">◆</span>
        <i>¡Diccio, todas las palabras y todas las conjugaciones!</i>
    </p>
    <div class="find"><Search big autofocus /></div>
    <p class="count">
        {diccio.count(diccio.STATS.words)} palabras, {diccio.count(diccio.STATS.senses)} acepciones,
        {diccio.count(diccio.STATS.conjugations)} verbos conjugados.
    </p>
</section>

<style>
    .home {
        max-width: 38rem;
        margin: clamp(1.5rem, 9vh, 6rem) auto 0;
    }

    .lemma {
        margin: 0;
        font-weight: 400;
        font-size: clamp(1.2rem, 3.6vw, 1.6rem);
        line-height: 1.4;
    }

    .headword {
        font: 700 clamp(3.2rem, 12vw, 5rem)/1 var(--narrow);
        text-transform: uppercase;
        letter-spacing: 0.01em;
        color: var(--accent);
        margin-right: 0.25rem;
    }

    .phon {
        font-family: var(--narrow);
        white-space: nowrap;
    }

    .pos {
        font-style: italic;
    }

    .etymology {
        color: var(--ink-soft);
        font-size: 0.82em;
    }

    .sense {
        margin: 1rem 0 2.4rem;
        font-size: clamp(1.15rem, 3.2vw, 1.35rem);
        line-height: 1.5;
    }

    .label {
        font-family: var(--small-caps);
        font-size: 0.92em;
        text-transform: lowercase;
        letter-spacing: 0.025em;
        color: var(--ink-soft);
        margin-right: 0.15em;
    }

    .word {
        color: inherit;
        text-decoration: underline 1px var(--accent-line);
        text-underline-offset: 0.18em;
    }

    .word:hover {
        color: var(--accent);
        text-decoration-color: currentColor;
    }

    .diamond {
        font-size: 0.7em;
        vertical-align: 0.12em;
        color: var(--accent);
    }

    .count {
        margin-top: 1.2rem;
        text-align: center;
        font: 400 0.95rem/1.5 var(--sans);
        color: var(--ink-faint);
    }
</style>
