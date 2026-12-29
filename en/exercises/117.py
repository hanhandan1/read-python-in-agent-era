def allowed(attempt):
    return 1 <= attempt <= 3
cases = [(2, True), (3, True), (4, False)]
failures = []
for attempt, expected in cases:
    actual = allowed(attempt)
    if actual != expected:
        failures.append((attempt, expected, actual))
print("FAIL", failures)
