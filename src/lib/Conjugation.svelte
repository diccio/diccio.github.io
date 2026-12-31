<script lang="py">
import diccio

verb: str
# The modes shown, each with its tenses and their forms: [(mode, [(tense, forms), …]), …]
modes: list
# Whether each mode has its heading, as on the page of the whole conjugation
titled: bool = True

# The links made here: inside two nested {#each … as (a, b)}, the outer loop's names read the inner loop's item
shown => [(mode, diccio.conjugation_href(verb, mode), [(name, diccio.conjugation_href(verb, mode, name), forms) for name, forms in tenses]) for mode, tenses in modes]
</script>

<div class="conjugation">
    {#each shown as (mode, link, tenses)}
        <section class="mode">
            {#if titled}<h2><a href={link}>{mode}</a></h2>{/if}
            <div class="tenses">
                {#each tenses as (name, href, forms)}
                    <div class="tense">
                        <h3><a href={href}>{name}</a></h3>
                        <ul>
                            {#each forms as form}<li>{form}</li>{/each}
                        </ul>
                    </div>
                {/each}
            </div>
        </section>
    {/each}
</div>

<style>
    .conjugation {
        margin: 0.6rem 0 1.4rem;
    }

    .mode {
        margin-top: 0.9rem;
    }

    h2 {
        margin: 0 0 0.6rem;
        padding-bottom: 0.25rem;
        border-bottom: 1px solid var(--ink);
        font-family: var(--small-caps);
        font-size: 1.02rem;
        font-weight: 500;
        text-transform: lowercase;
        letter-spacing: 0.05em;
    }

    h2 a {
        color: var(--ink);
        text-decoration: none;
    }

    h2 a:hover {
        color: var(--accent);
    }

    .tenses {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(12rem, 1fr));
        gap: 0.9rem 1.6rem;
    }

    h3 {
        margin: 0 0 0.15rem;
        font-size: 1rem;
        font-weight: 400;
        font-style: italic;
    }

    h3 a {
        text-decoration: none;
    }

    h3 a:hover {
        text-decoration: underline;
        text-underline-offset: 0.18em;
    }

    ul {
        margin: 0;
        padding: 0;
        list-style: none;
        font-size: 1rem;
        line-height: 1.45;
    }
</style>
