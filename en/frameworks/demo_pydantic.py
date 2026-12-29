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
