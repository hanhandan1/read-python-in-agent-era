from io import StringIO
stream = StringIO("A\n\nB\n")
while (line := stream.readline().strip()):
    print(repr(line))
stream.close()
