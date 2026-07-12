import json
import os

import jsonschema
import pytest

from utils.client import client

SCHEMAS_DIR = os.path.join(os.path.dirname(__file__), "..", "schemas")


def load_schema(filename):
    with open(os.path.join(SCHEMAS_DIR, filename)) as f:
        return json.load(f)


USER_SINGLE_SCHEMA = load_schema("user_single_schema.json")
USER_LIST_SCHEMA = load_schema("user_list_schema.json")


def test_single_user_response_matches_schema():
    response = client.get("/users/2")
    assert response.status_code == 200
    jsonschema.validate(instance=response.json(), schema=USER_SINGLE_SCHEMA)


def test_user_list_response_matches_schema():
    response = client.get("/users", params={"page": 2})
    assert response.status_code == 200
    jsonschema.validate(instance=response.json(), schema=USER_LIST_SCHEMA)


def test_schema_rejects_missing_required_field():
    broken_payload = {
        "data": {
            "id": 2,
            "email": "janet.weaver@reqres.in",
            # first_name intentionally omitted
            "last_name": "Weaver",
            "avatar": "https://reqres.in/img/faces/2-image.jpg",
        },
        "support": {"url": "https://reqres.in/#support-heading", "text": "some text"},
    }
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(instance=broken_payload, schema=USER_SINGLE_SCHEMA)


def test_schema_rejects_wrong_field_type():
    broken_payload = {
        "data": {
            "id": "2",  # should be an integer, not a string
            "email": "janet.weaver@reqres.in",
            "first_name": "Janet",
            "last_name": "Weaver",
            "avatar": "https://reqres.in/img/faces/2-image.jpg",
        },
        "support": {"url": "https://reqres.in/#support-heading", "text": "some text"},
    }
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(instance=broken_payload, schema=USER_SINGLE_SCHEMA)
