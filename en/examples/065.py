import urllib.parse
from urllib.parse import urlsplit
print(urllib.parse.__package__)
print(urlsplit.__module__)
print(urlsplit is urllib.parse.urlsplit)
