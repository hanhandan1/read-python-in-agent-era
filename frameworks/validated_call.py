"""Pydantic v2. Every case stays local. No tools run until validation succeeds."""
import inspect

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator


class Arguments(BaseModel):
    model_config = ConfigDict(extra="forbid")
    page: int = Field(ge=1, le=10)
    topic: str = Field(min_length=1)

    @field_validator("topic")
    @classmethod
    def trim_topic(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("blank topic")
        return value.strip()


class Call(BaseModel):
    name: str
    args: Arguments


def lookup(topic: str, page: int) -> str:
    return f"{topic} / {page}"


def dispatch(raw):
    call = Call.model_validate(raw, strict=True)
    if call.name != "lookup":
        raise LookupError(call.name)
    return lookup(**call.args.model_dump())


def main():
    sample = {"name": "lookup", "args": {"page": 3, "topic": "  Python "}}
    model = Call.model_validate(sample)
    assert Call.model_validate_json(model.model_dump_json()) == model
    assert Arguments.model_validate({"page": "3", "topic": "A"}).page == 3
    assert inspect.isfunction(BaseModel.model_validate.__func__)
    print(dispatch(sample))
    for change in [{"page": "3"}, {"page": True}, {"page": 11}, {"topic": " "}, {"extra": 1}]:
        try:
            dispatch({"name": "lookup", "args": sample["args"] | change})
        except ValidationError as error:
            issue = error.errors()[0]
            print(".".join(issue["loc"]), issue["type"])
        else:
            raise AssertionError(change)
    try:
        dispatch(sample | {"name": "edit"})
    except LookupError:
        print("blocked")
    else:
        raise AssertionError("tool gate")


if __name__ == "__main__":
    main()
