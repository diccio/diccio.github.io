# A verb's conjugation, put back together from what the dictionary's files keep of it: the simple
# tenses, each person's forms, and whether the compound tenses follow from haber and the participle.
# The dictionary's build runs this same module to check, verb by verb, that nothing differs from the
# Wiktionary's tables; a verb for which anything would differ keeps all its tenses as they are.

# The tenses, in the order of the Real Academia's tables: (mode, tense, personal)
TENSES = [
    ("Formas no personales", "Infinitivo", False), ("Formas no personales", "Infinitivo compuesto", False),
    ("Formas no personales", "Gerundio", False), ("Formas no personales", "Gerundio compuesto", False),
    ("Formas no personales", "Participio", False),
    ("Indicativo", "Presente", True), ("Indicativo", "Pretérito imperfecto", True),
    ("Indicativo", "Pretérito perfecto simple", True), ("Indicativo", "Futuro simple", True),
    ("Indicativo", "Condicional simple", True), ("Indicativo", "Pretérito perfecto compuesto", True),
    ("Indicativo", "Pretérito pluscuamperfecto", True), ("Indicativo", "Pretérito anterior", True),
    ("Indicativo", "Futuro compuesto", True), ("Indicativo", "Condicional compuesto", True),
    ("Subjuntivo", "Presente", True), ("Subjuntivo", "Pretérito imperfecto", True),
    ("Subjuntivo", "Futuro simple", True), ("Subjuntivo", "Pretérito perfecto compuesto", True),
    ("Subjuntivo", "Pretérito pluscuamperfecto", True), ("Subjuntivo", "Futuro compuesto", True),
    ("Imperativo", "Afirmativo", True),
]
MODES = ["Indicativo", "Subjuntivo", "Imperativo", "Formas no personales"]
PARTICIPLE = 4
IMPERATIVE = 21

# The persons, slot by slot: yo, tú, vos, él…, nosotros, vosotros, ellos…; the imperative's
PRONOUNS = ["yo", "tú", "vos", "él, ella, usted", "nosotros", "vosotros", "ellos, ellas, ustedes"]
IMPERATIVE_PERSONS = ["", "tú", "vos", "usted", "nosotros", "vosotros", "ustedes"]

# Haber in each compound tense, slot by slot, its two forms where it has two
HABER = {
    1: ["haber"], 3: ["habiendo"],
    10: ["he", "has", "has", "ha", "hemos", "habéis", "han"],
    11: ["había", "habías", "habías", "había", "habíamos", "habíais", "habían"],
    12: ["hube", "hubiste", "hubiste", "hubo", "hubimos", "hubisteis", "hubieron"],
    13: ["habré", "habrás", "habrás", "habrá", "habremos", "habréis", "habrán"],
    14: ["habría", "habrías", "habrías", "habría", "habríamos", "habríais", "habrían"],
    18: ["haya", "hayas", ["hayas", "hayás"], "haya", "hayamos", "hayáis", "hayan"],
    19: [["hubiera", "hubiese"], ["hubieras", "hubieses"], ["hubieras", "hubieses"], ["hubiera", "hubiese"],
         ["hubiéramos", "hubiésemos"], ["hubierais", "hubieseis"], ["hubieran", "hubiesen"]],
    20: ["hubiere", "hubieres", "hubieres", "hubiere", "hubiéremos", "hubiereis", "hubieren"],
}
# The pronoun a pronominal verb puts before haber, slot by slot (acordarse: me he acordado)
REFLEXIVE = ["me", "te", "te", "se", "nos", "os", "se"]


def alternatives(slot):
    """A slot's forms as a list: none, one, or the two of a tense that has two (tuviera, tuviese)."""
    if not slot:
        return []
    return slot if isinstance(slot, list) else [slot]


def compound(tense, verb, participle):
    """A compound tense from haber and the participle, slot by slot; a pronominal verb's pronoun goes
    before haber, or after it in the infinitive and the gerund (haberse, habiéndose)."""
    pronominal = verb.endswith("se")
    out = []
    for person, aux in enumerate(HABER[tense]):
        forms = []
        for said in alternatives(aux):
            if not pronominal:
                forms.append(said + " " + participle)
            elif tense == 1:
                forms.append("haberse " + participle)
            elif tense == 3:
                forms.append("habiéndose " + participle)
            else:
                forms.append(REFLEXIVE[person] + " " + said + " " + participle)
        out.append(forms[0] if len(forms) == 1 else forms)
    return out


def table(verb, kept):
    """The full conjugation, [[tense, slots], …], from what a file keeps of a verb: {"t": tenses,
    "h": 1 when haber gives the compound tenses}."""
    tenses = {tense: slots for tense, slots in kept["t"]}
    tenses[0] = [verb]
    if kept.get("h") and PARTICIPLE in tenses:
        participle = alternatives(tenses[PARTICIPLE][0])[0]
        for tense in HABER:
            tenses[tense] = compound(tense, verb, participle)
    return [[tense, tenses[tense]] for tense in sorted(tenses)]


def lines(tense, slots):
    """A tense's lines as the page shows them: yo tengo, tú tienes…; ten (tú); teniendo."""
    out = []
    for person, slot in enumerate(slots):
        forms = alternatives(slot)
        if not forms:
            continue
        said = " o ".join(forms)
        if not TENSES[tense][2]:
            out.append(said)
        elif tense == IMPERATIVE:
            out.append(said + " (" + IMPERATIVE_PERSONS[person] + ")")
        else:
            out.append(PRONOUNS[person] + " " + said)
    return out


def by_mode(full):
    """A full conjugation's tenses grouped by mode, in the grammar's order, with their lines, leaving
    out the modes the verb lacks: [(mode, [(tense, lines), …]), …]."""
    groups = [(mode, [(TENSES[tense][1], lines(tense, slots)) for tense, slots in full if TENSES[tense][0] == mode])
              for mode in MODES]
    return [(mode, [(name, said) for name, said in tenses if said]) for mode, tenses in groups if any(said for name, said in tenses)]


def slug(name):
    """A mode or a tense as its address writes it: « Pretérito imperfecto » is pretérito-imperfecto."""
    return name.lower().replace(" ", "-")


def keep(verb, full):
    """What a file keeps of a verb's tables, {"t": tenses, "h": 1}, the compound tenses left out
    only if haber gives them back exactly."""
    tenses = dict((tense, slots) for tense, slots in full)
    simple = [[tense, slots] for tense, slots in full if tense not in HABER and tense != 0]
    if PARTICIPLE in tenses:
        participle = alternatives(tenses[PARTICIPLE][0])
        if len(participle) == 1 and all(tenses.get(tense) == compound(tense, verb, participle[0]) for tense in HABER):
            return {"t": simple, "h": 1}
    return {"t": [[tense, slots] for tense, slots in full if tense != 0]}
