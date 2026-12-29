ROWS = (
    ("R1", "public", "weekend self-service returns"),
    ("R2", "internal", "roster"),
    ("R3", "public", "replacement at front desk"),
)


def search(terms):
    if not terms:
        return []
    hits = []
    for key, scope, text in ROWS:
        if scope != "public":
            continue
        if all(term in text for term in terms):
            hits.append((key, text))
    return hits
