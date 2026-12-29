from math import ceil
slow = 1
ms = [10] * (20 - slow) + [900] * slow
rank = ceil(0.95 * len(ms))
print(sorted(ms)[rank - 1], max(ms))
