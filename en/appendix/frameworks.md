[简体中文](../../appendix/frameworks.md) · [Contents](../SUMMARY.md)

# Five labs for one book request

Trace note number three from raw input through validation, routing, transport and persistence. The two clients illustrate different boundaries. [Set up the isolated environment](../frameworks/README.md). No key, live port or remote database is needed.

## 1 · Which page values are accepted?

Compare a numeric string, a real integer and an out-of-range value. Conversion policy and bounds are independent.

[pydantic](../frameworks/demo_pydantic.py)

```python
from pydantic import BaseModel, Field, ValidationError
class Query(BaseModel):
    page: int = Field(ge=1, le=10)
for value in ["3", 3, 11]:
    for strict in [False, True]:
        try:
            item = Query.model_validate({"page": value}, strict=strict)
        except ValidationError as exc:
            print(repr(value), strict, "denied", exc.errors()[0]["loc"][0])
        else:
            print(repr(value), strict, "PASS", item.page, type(item.page).__name__)
```

|Line|Code|Reason|
|---:|---|---|
|1|`from pydantic import BaseModel, Field, ValidationError`|Import validation, field constraints and the expected error.|
|2|`class Query(BaseModel):`|Describe the request.|
|3|`page: int = Field(ge=1, le=10)`|Require an integer from one through ten.|
|4|`for value in ["3", 3, 11]:`|Keep the input types distinct.|
|5|`for strict in [False, True]:`|Try conversion and strict validation.|
|6|`try:`|Limit the guarded operation.|
|7|`item = Query.model_validate({"page": value}, strict=strict)`|Validate a Python mapping.|
|8|`except ValidationError as exc:`|Catch structured validation errors.|
|9|`print(repr(value), strict, "denied", exc.errors()[0]["loc"][0])`|Expose the failing field.|
|10|`else:`|Handle accepted records.|
|11|`print(repr(value), strict, "PASS", item.page, type(item.page).__name__)`|Compare stored value and type.|

```text
'3' False PASS 3 int
'3' True denied page
3 False PASS 3 int
3 True PASS 3 int
11 False denied page
11 True denied page
```

Why does eleven fail twice? Strictness changes conversion, while both paths enforce the same maximum.

## 2 · When is a handler called?

Follow route registration before looking for a network request. Path and query inputs have different sources.

[fastapi](../frameworks/demo_fastapi.py)

```python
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
```

|Line|Code|Reason|
|---:|---|---|
|1|`from fastapi import FastAPI`|Import the application type.|
|2|`app = FastAPI()`|Create an application.|
|3|`@app.get("/notes/{number}")`|Register a GET route.|
|4|`def read_note(number: int, brief: bool = False):`|Declare a required path number and optional Boolean.|
|5|`print("inside handler")`|Leave an observable marker in the handler.|
|6|`return {"number": number, "brief": brief}`|Describe the reply.|
|7|`spec = app.openapi()`|Generate documentation without serving a request.|
|8|`route = spec["paths"]["/notes/{number}"]["get"]`|Locate this operation.|
|9|`params = route["parameters"]`|Select its parameter descriptions.|
|10|`for field in sorted(params, key=lambda p: p["name"]):`|Sort by name for reproducibility.|
|11|`print(field["name"], field["in"], field.get("required", False), field["schema"]["type"])`|Compare location, requirement and type.|

```text
brief query False boolean
number path True integer
```

Why is the marker absent? Schema generation inspects the callable without invoking it.

## 3 · Who produced the response?

Follow the injected transport. The fixture receives a built request and returns a local response.

[httpx](../frameworks/demo_httpx.py)

```python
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
```

|Line|Code|Reason|
|---:|---|---|
|1|`import httpx`|Load the client.|
|2|`def answer(request):`|Define a mock transport handler.|
|3|`print(request.method, request.url.path)`|Inspect method and path.|
|4|`number = request.url.params["number"]`|Read the decoded query field.|
|5|`return httpx.Response(200, json={"received": number})`|Construct a successful response.|
|6|`transport = httpx.MockTransport(answer)`|Install the handler as a transport.|
|7|`with httpx.Client(transport=transport, trust_env=False) as client:`|Close the client reliably and ignore proxy settings.|
|8|`response = client.get("https://example.invalid/lookup", params={"number": 3})`|Send through the mock with an integer parameter.|
|9|`response.raise_for_status()`|Check HTTP status.|
|10|`value = response.json()["received"]`|Read the returned field.|
|11|`print(value, type(value).__name__)`|Verify the received type.|

```text
GET /lookup
3 str
```

Why a string? The integer crossed a query string boundary. A successful mock does not demonstrate a working remote service.

## 4 · What does a prepared request contain?

A request draft has no session context until prepared through that session.

[requests](../frameworks/demo_requests.py)

```python
import requests
draft = requests.Request("GET", "https://example.invalid/notes", params={"q": "A&B"})
with requests.Session() as session:
    session.trust_env = False
    session.headers["X-Reader"] = "book"
    ready = session.prepare_request(draft)
    print(ready.method, ready.path_url)
    print(ready.headers.get("X-Reader", "missing"))
```

|Line|Code|Reason|
|---:|---|---|
|1|`import requests`|Load Requests.|
|2|`draft = requests.Request("GET", "https://example.invalid/notes", params={"q": "A&B"})`|Provide a value containing a reserved character.|
|3|`with requests.Session() as session:`|Manage a session.|
|4|`session.trust_env = False`|Disable environment settings.|
|5|`session.headers["X-Reader"] = "book"`|Set a session default.|
|6|`ready = session.prepare_request(draft)`|Prepare the draft in the session.|
|7|`print(ready.method, ready.path_url)`|Inspect encoding and method.|
|8|`print(ready.headers.get("X-Reader", "missing"))`|Look for the inherited header.|

```text
GET /notes?q=A%26B
book
```

Would draft.prepare inherit the custom header? It has no access to this session. No send call occurs here.

## 5 · When does a query execute?

Write through one session and read through another. Keep both on the same in-memory engine.

[sqlalchemy](../frameworks/demo_sqlalchemy.py)

```python
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column
class Base(DeclarativeBase):
    pass
class Note(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column()
engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as writer:
    writer.add_all([Note(id=2, title="contents"), Note(id=3, title="function")])
    writer.commit()
query = select(Note).where(Note.id >= 3).order_by(Note.id)
with Session(engine) as reader:
    notes = reader.scalars(query).all()
    print([(note.id, note.title) for note in notes])
engine.dispose()
```

|Line|Code|Reason|
|---:|---|---|
|1|`from sqlalchemy import create_engine, select`|Load engine and query helpers.|
|2|`from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column`|Import ORM mapping and session tools.|
|3|`class Base(DeclarativeBase):`|Define a declarative base.|
|4|`pass`|Leave configuration at its defaults.|
|5|`class Note(Base):`|Declare an entity.|
|6|`__tablename__ = "notes"`|Select a table name.|
|7|`id: Mapped[int] = mapped_column(primary_key=True)`|Map the primary key.|
|8|`title: Mapped[str] = mapped_column()`|Map a text field.|
|9|`engine = create_engine("sqlite://")`|Create a temporary engine.|
|10|`Base.metadata.create_all(engine)`|Create the tables.|
|11|`with Session(engine) as writer:`|Begin a writer session.|
|12|`writer.add_all([Note(id=2, title="contents"), Note(id=3, title="function")])`|Stage two entities.|
|13|`writer.commit()`|Flush and commit the writes.|
|14|`query = select(Note).where(Note.id >= 3).order_by(Note.id)`|Describe ordering and filtering.|
|15|`with Session(engine) as reader:`|Open a reader.|
|16|`notes = reader.scalars(query).all()`|Execute and collect entities.|
|17|`print([(note.id, note.title) for note in notes])`|Display selected attributes.|
|18|`engine.dispose()`|Release engine resources.|

```text
[(3, 'function')]
```

Why only one row? The condition keeps IDs at least three. Building select alone never fetches rows.
