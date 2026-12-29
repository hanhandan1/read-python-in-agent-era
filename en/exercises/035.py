def count_cards(item):
    if not isinstance(item, list):
        return 1
    total = 0
    for child in item:
        total += count_cards(child)
    return total
cards = ["entry", ["rules", ["example", "supplement"]], []]
print(count_cards(cards))
