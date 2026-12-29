from io import StringIO
stream = StringIO("甲\n\n乙\n")
while (line := stream.readline()):
    print(repr(line))
stream.close()
