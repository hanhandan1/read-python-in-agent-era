cases = [(2, True), (3, True), (4, False)]
options = [lambda n: n <= 4, lambda n: n <= 3]
for index, rule in enumerate(options):
    if all(rule(n) == want for n, want in cases):
        print(index, rule(4))
        break
