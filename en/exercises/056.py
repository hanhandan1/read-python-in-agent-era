class Batch:
    def __init__(self, items):
        self.items = items
    def __len__(self):
        return len(self.items)
batch = Batch([])
print(len(batch))
print("run" if batch is not None else "skip")
