from fastapi import FastAPI
app = FastAPI()
@app.get("/notes/{number}")
def read_note(number: int, brief: bool = False):
    print("inside handler")
    return {"number": number, "brief": brief}
spec = app.openapi()
route = spec["paths"]["/notes/{number}"]["get"]
params = route["parameters"]
for field in sorted(params, key=lambda p: p["name"]):
    print(field["name"], field["in"], field.get("required", False), field["schema"]["type"])
