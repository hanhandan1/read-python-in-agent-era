class Meter:
    def __init__(self):
        self.used = 0
    def add(self, n):
        self.used += n
meter = Meter()
record = meter.add
record(3)
Meter.add(Meter(), 2)
print(meter.used)
