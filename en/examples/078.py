from urllib.parse import urlencode, urlsplit, parse_qs
params = {"q": "A&B", "page": 2}
query = urlencode(params)
url = "https://example.invalid/books?" + query
print(url)
print(parse_qs(urlsplit(url).query))
