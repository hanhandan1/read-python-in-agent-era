import httpx
def answer(request):
    print(request.method, request.url.path)
    number = request.url.params["number"]
    return httpx.Response(200, json={"received": number})
transport = httpx.MockTransport(answer)
with httpx.Client(transport=transport, trust_env=False) as client:
    response = client.get("https://example.invalid/lookup", params={"number": 3})
    response.raise_for_status()
    value = response.json()["received"]
    print(value, type(value).__name__)
