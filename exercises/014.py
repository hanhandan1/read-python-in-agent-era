requested = None
missing = requested is None
retries = 3 if missing else requested
print(missing, retries)
