from io import StringIO
stream = StringIO("A\n\nB\n")
while (line := stream.readline()):
    print(repr(line))
stream.close()
