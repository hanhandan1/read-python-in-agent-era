def count_cards(item):
    if not isinstance(item, list):
        return 1
    total = 0
    for child in item:
        total += count_cards(child)
    return total
cards = ["入口", ["规则", ["举例", "补充"]], []]
print(count_cards(cards))
