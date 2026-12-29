ROWS = (
    ("R1", "公开", "周末可自助还书"),
    ("R2", "内部", "值班表"),
    ("R3", "公开", "补卡请到前台"),
)


def search(terms):
    if not terms:
        return []
    hits = []
    for key, scope, text in ROWS:
        if scope != "公开":
            continue
        if all(term in text for term in terms):
            hits.append((key, text))
    return hits
