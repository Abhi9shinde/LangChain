# Structured output and schemas

Source files covered:

- [`Structured_Output/pydanticDemo.py`](../../Structured_Output/pydanticDemo.py)
- [`Structured_Output/structuredJson.py`](../../Structured_Output/structuredJson.py)
- [`Structured_Output/structuredPydantic.py`](../../Structured_Output/structuredPydantic.py)
- [`Structured_Output/typedDict.py`](../../Structured_Output/typedDict.py)
- [`Structured_Output/typedDict_annotation.py`](../../Structured_Output/typedDict_annotation.py)

Structured output asks a model for data with a known shape instead of
unstructured prose. This is useful when code must reliably access fields,
store records, route decisions, or validate user-facing results.

## Pydantic fundamentals: `pydanticDemo.py`

- `BaseModel` is the base class for a validated data model.
- `Optional[int]` means `age` may be an integer or `None`.
- `Student` defines `name` with a default, optional `age`, and `cgpa`.
- `Field(gt=0.0, lt=10.0, description=...)` adds numeric constraints and
  metadata.
- `newStudent` is an ordinary input dictionary.
- `Student(**newStudent)` maps dictionary keys to model fields and validates
  them.
- `print(student)` displays the resulting model.

The current value `cgpa=18.5` violates `lt=10.0`, so this example should raise
a Pydantic validation error rather than create a student. That failure is a
useful demonstration of runtime validation. `EmailStr` is imported and shown
as a commented field; enabling it also requires the email-validation
dependency.

## Raw JSON schema: `structuredJson.py`

- Configure a Google chat model.
- Define `json_schema` with an object title, properties, descriptions, types,
  nullable fields, an enum for sentiment, and required fields.
- `model.with_structured_output(json_schema)` creates a model wrapper that
  requests this shape.
- `invoke` sends a long product review.
- `print(result)` displays the structured result.

This approach is provider-neutral at the schema level and is useful when a
schema is generated dynamically. The schema itself is detailed: arrays hold
strings, `sentiment` is restricted to `pos` or `neg`, and `pros`, `cons`, and
`name` may be null.

## Pydantic structured output: `structuredPydantic.py`

- Define `Review(BaseModel)` with fields for themes, summary, sentiment, pros,
  and cons.
- `Field(description=...)` documents the desired meaning for several fields.
- `model.with_structured_output(Review)` combines model output with the
  Pydantic schema.
- Invoke it with the product review and access `result.summary` and
  `result.sentiment`.

This is generally safer for application code because the result is a typed,
validated object. The current schema makes all list fields required and does
not restrict `sentiment` to a literal set; those are choices to revisit in a
production schema.

## Basic `TypedDict`: `typedDict.py`

- Define `Review(TypedDict)` with `summary` and `sentiment`.
- Pass the type to `with_structured_output`.
- Invoke with a negative review.
- Read fields with dictionary syntax: `result["summary"]`.

`TypedDict` documents the expected dictionary shape and helps static type
checkers, but unlike Pydantic it does not validate values at runtime. It is a
lightweight choice when the provider already enforces the shape sufficiently.

## Annotated `TypedDict`: `typedDict_annotation.py`

- `Annotated` attaches descriptions to fields.
- `key` is a list of themes, `summary` is text, `sentiment` is text, and
  `pros`/`cons` are optional lists.
- The annotated type is passed to `with_structured_output`.
- The result is accessed with dictionary keys.

Descriptions help the model understand what each field means. `Optional` in
this example describes a nullable value, but whether a field may be omitted is
schema/provider dependent; make required versus optional behavior explicit
when that distinction matters.

## Choosing a schema

| Choice | Result | Validation | Best learning use |
|---|---|---|---|
| Raw JSON schema | dictionary-like structured data | schema/provider dependent | dynamic schemas |
| `TypedDict` | dictionary | mostly static typing | lightweight contracts |
| Pydantic model | model instance | runtime validation | reliable application boundaries |

Structured output does not make model responses magically truthful. It makes
the shape easier to consume; descriptions, constraints, provider support, and
error handling still matter.
