import pytest_check as check
from pydantic import ValidationError, BaseModel
from requests import Response


def validate_json_schema(schema_model: type[BaseModel], response: Response) -> None:
    """
    Validates that response has valid and corresponding JSON Schema. Validates fields and types of fields.
    If fails raises ValidationError.
    :param schema_model: reference JSON Schema model
    :param response: api response to validate
    :return:
    """
    try:
        schema_model.model_validate(response)
    except ValidationError as e:
        check.is_true(False, msg=f"JSON Schema mismatch:\n{e.json(indent=2)}")
