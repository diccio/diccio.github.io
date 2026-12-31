<script lang="py">
import diccio
importjs {page} from "$app/state"
importjs {browser} from "$app/environment"
importjs Article from "#lib/Article.svelte"

# What load() found: the article, or the words spelt alike, or nothing
data: dict

word => diccio.asked(page.url)
# A query is not read while prerendering: the form or variant a page comes from is named in the
# browser. An absent parameter is JavaScript's null, not None: ask whether it is there
variant => (1 if page.url.searchParams.has("variante") else 0) if browser else 0
form => next((page.url.searchParams.get(name) for name in ("variante", "de") if page.url.searchParams.has(name)), None) if browser else None
# The first definition, which previews and search engines show
description => next((sense["d"] for entry in data.get("entries") or [] for sense in entry.get("s", [])), None) or "Definición de «" + word + "»: acepciones, ejemplos, pronunciación, sinónimos, según el Wikcionario."
</script>

<svelte:head>
    <title>{word[:1].upper() + word[1:] + ", definición" if data.get("entries") else word} · Diccio</title>
    <meta name="description" content={description} />
    <meta property="og:description" content={description} />
</svelte:head>

{#if data.get("entries")}
    <Article word={data.word} entries={data.entries} before={data.before} after={data.after} also={data.get("also")} {form} {variant} />
{:else if data.get("choices")}
    <div class="prose">
        <h1>{word}</h1>
        <p>Varias palabras se escriben así, salvo por un acento o una mayúscula:</p>
        <ul class="choices">
            {#each data.choices as choice}<li><a href={diccio.href(choice)}>{choice}</a></li>{/each}
        </ul>
    </div>
{:else}
    <div class="prose">
        <h1>{word}</h1>
        <p>Esta palabra no está en el diccionario.</p>
        {#if data.get("near")}
            <p>Quizás:</p>
            <ul class="choices">
                {#each data.near as near}<li><a href={diccio.href(near.word, near.get("form"), near.get("variant"))}>{near.word}</a></li>{/each}
            </ul>
        {/if}
    </div>
{/if}

<style>
    .choices {
        padding-left: 1.2rem;
        font: 600 1.15rem/1.8 var(--sans);
    }

    .choices a {
        text-decoration: none;
    }
</style>
