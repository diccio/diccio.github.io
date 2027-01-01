import diccio
import conjugacion

__js__ = {"@sveltejs/kit": ["redirect"]}

# Every conjugation, mode and tense is written at build (vite.config.js lists them); an address
# spelt otherwise is drawn in the browser by the shared page
prerender = "auto"


def _named(names, spelled):
    """The name among these that an address spells, whatever its accents and capitals."""
    wanted = diccio.key(spelled.replace(" ", "-"))
    return next((name for name in names if diccio.key(conjugacion.slug(name)) == wanted), None)


async def load(event):
    verb, mode, tense = diccio.conjugation_asked(event["js"].url)
    answer = await diccio.find(verb, False)
    # A conjugated form or another spelling leads to its verb's conjugation (tengo → tener)
    if answer.get("go"):
        redirect(307, diccio.conjugation_href(answer["go"], mode, tense))
    entry = next((e for e in answer.get("entries", []) if e.get("c") is not None), None)
    full = await diccio.conjugation(entry["c"], answer["word"]) if entry else None
    found_mode = found_tense = None
    if full:
        groups = conjugacion.by_mode(full)
        found_mode = _named([name for name, tenses in groups], mode) if mode else None
        tenses = next((tenses for name, tenses in groups if name == found_mode), [])
        found_tense = _named([name for name, forms in tenses], tense) if tense and found_mode else None
        # An address spelt otherwise, Presente or presente, gives way to the page's own: presente
        if (found_mode and conjugacion.slug(found_mode) != mode) or (found_tense and conjugacion.slug(found_tense) != tense):
            redirect(307, diccio.conjugation_href(answer["word"], found_mode, found_tense or tense))
    return {"found": answer, "entry": entry, "full": full, "mode": found_mode, "tense": found_tense}
