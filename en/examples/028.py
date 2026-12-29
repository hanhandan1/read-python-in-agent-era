from io import StringIO
stream = StringIO("unknown")
try:
    value = int(stream.read())
except ValueError:
    print("invalid format")
else:
    print(value)
finally:
    stream.close()
print(stream.closed)
