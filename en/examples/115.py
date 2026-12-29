import traceback
def parse(raw):
    return int(raw)
def load(raw):
    return parse(raw)
try:
    print(load("ten"))
except ValueError as error:
    frames = traceback.extract_tb(error.__traceback__)
    print(type(error).__name__, [f.name for f in frames[-2:]])
