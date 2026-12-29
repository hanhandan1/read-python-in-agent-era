from io import StringIO
stream = StringIO("42")
try:
    value = int(stream.read())
except ValueError:
    print("格式有误")
else:
    print(value)
finally:
    stream.close()
print(stream.closed)
