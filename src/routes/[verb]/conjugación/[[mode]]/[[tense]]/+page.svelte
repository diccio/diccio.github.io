<script lang="py">
import diccio
import conjugacion
importjs {page} from "$app/state"
importjs Conjugation from "#lib/Conjugation.svelte"

# What load() found: the word, its verb entry and conjugation, the mode and tense the address names
data: dict

# The verb, mode and tense as the address spells them: /tener/conjugación/indicativo/presente/
asked => diccio.conjugation_asked(page.url)
found => data["found"]
full => data["full"]
entry => data["entry"]
modes => conjugacion.by_mode(full) if full else []
mode_names => [name for name, tenses in modes]
mode => data["mode"]
mode_tenses => next((tenses for name, tenses in modes if name == mode), [])
tense_names => [name for name, forms in mode_tenses]
tense => data["tense"]
forms => next((f for name, f in mode_tenses if name == tense), [])
trail => " ".join(name.lower() for name in (mode, tense) if name)
detail => (": " + trail if trail else "")
title => asked[0][:1].upper() + asked[0][1:] + ", conjugación" + detail
description => "Conjugación del verbo " + asked[0] + detail + (", en todas las personas." if tense else (", en todos sus tiempos." if mode else " en todos los tiempos: indicativo, subjuntivo, imperativo y formas no personales."))
</script>

<svelte:head>
    <title>{title} · Diccio</title>
    <meta name="description" content={description} />
    <meta property="og:description" content={description} />
</svelte:head>

{#snippet siblings(names, current, of_mode, label)}
    <nav class="siblings" aria-label={label}>
        {#each names as name}
            {#if name == current}
                <span aria-current="page">{name}</span>
            {:else}
                <a href={diccio.conjugation_href(found.word, of_mode, name) if of_mode else diccio.conjugation_href(found.word, name)}>{name}</a>
            {/if}
        {/each}
    </nav>
{/snippet}

{#if entry and full}
    <article class="page" lang="es">
        <h1 class="lemma">
            <a class="headword" href={diccio.href(found.word)}>{found.word}</a>
            <span class="pos">{entry.p}</span>
            <span class="trail">
                {#if asked[1]}<a href={diccio.conjugation_href(found.word)}>conjugación</a>{:else}<span>conjugación</span>{/if}
                {#if mode}
                    <span class="step" aria-hidden="true">›</span>
                    {#if asked[2]}<a href={diccio.conjugation_href(found.word, mode)}>{mode}</a>{:else}<span>{mode}</span>{/if}
                {/if}
                {#if tense}<span class="step" aria-hidden="true">›</span> <span>{tense}</span>{/if}
            </span>
        </h1>
        {#if not asked[1]}
            <Conjugation verb={found.word} {modes} />
        {:else if not mode}
            <p class="missing">El verbo «{found.word}» no tiene el modo «{asked[1]}».</p>
            {@render siblings(mode_names, None, None, "Modos")}
        {:else if not asked[2]}
            <Conjugation verb={found.word} modes={[(mode, mode_tenses)]} titled={False} />
            {@render siblings(mode_names, mode, None, "Modos")}
        {:else if not tense}
            <p class="missing">El verbo «{found.word}» no tiene el tiempo «{asked[2]}» en {mode.lower()}.</p>
            {@render siblings(tense_names, None, mode, "Tiempos")}
        {:else}
            <ul class="forms">
                {#each forms as form}<li>{form}</li>{/each}
            </ul>
            {@render siblings(tense_names, tense, mode, "Tiempos")}
        {/if}
    </article>
{:else if found.get("choices")}
    <div class="page prose">
        <h1>{asked[0]}</h1>
        <p>Varias palabras se escriben así, salvo por un acento o una mayúscula:</p>
        <ul class="choices">
            {#each found.choices as choice}<li><a href={diccio.conjugation_href(choice, asked[1], asked[2])}>{choice}</a></li>{/each}
        </ul>
    </div>
{:else}
    <div class="page prose">
        <h1>{asked[0]}</h1>
        {#if found.get("entries")}
            <p>«<a href={diccio.href(found.word)}>{found.word}</a>» no es un verbo: no tiene conjugación.</p>
        {:else}
            <p>Esta palabra no está en el diccionario.</p>
        {/if}
    </div>
{/if}

<style>
    .page {
        max-width: 52rem;
        margin: 0 auto;
    }

    .lemma {
        margin: 0 0 0.4rem;
        font-weight: 400;
        font-size: 1.25rem;
        line-height: 1.4;
    }

    .headword {
        font: 700 2.1rem/1.1 var(--narrow);
        text-transform: uppercase;
        letter-spacing: 0.015em;
        color: var(--accent);
        text-decoration: none;
        margin-right: 0.3rem;
    }

    .headword:hover {
        text-decoration: underline;
        text-underline-offset: 0.12em;
        text-decoration-thickness: 2px;
    }

    .pos {
        font-style: italic;
    }

    /* The address read as a path: conjugación › indicativo › presente, each step back a link */
    .trail {
        margin-left: 0.3rem;
        font-family: var(--small-caps);
        text-transform: lowercase;
        letter-spacing: 0.03em;
        color: var(--ink-soft);
    }

    .trail a,
    .siblings a {
        text-decoration: none;
    }

    .trail a:hover,
    .siblings a:hover {
        text-decoration: underline;
        text-underline-offset: 0.18em;
    }

    .step {
        margin: 0 0.15rem;
        color: var(--ink-faint);
    }

    /* The other modes of the verb, or the other tenses of the mode, at the foot of the page */
    .siblings {
        display: flex;
        flex-wrap: wrap;
        gap: 0.2rem 1.15rem;
        margin: 1.4rem 0 0.4rem;
        padding-top: 0.6rem;
        border-top: 1px solid var(--rule);
        font-family: var(--small-caps);
        font-size: 1.02rem;
        text-transform: lowercase;
        letter-spacing: 0.04em;
    }

    .siblings [aria-current] {
        color: var(--ink);
        font-weight: 500;
        box-shadow: 0 2px 0 var(--accent);
    }

    .forms {
        margin: 1.2rem 0 0;
        padding: 0;
        list-style: none;
        font-size: 1.35rem;
        line-height: 1.7;
    }

    .missing {
        margin: 1rem 0 0.2rem;
    }

    .choices {
        padding-left: 1.2rem;
        font: 600 1.15rem/1.8 var(--sans);
    }

    .choices a {
        text-decoration: none;
    }
</style>
