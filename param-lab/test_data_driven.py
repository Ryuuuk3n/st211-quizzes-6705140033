import json
import pytest

def load_cases():
    with open("test_cases.json") as f:
        data = json.load(f)
    return [(case["input"], case["expected"]) for case in data]

@pytest.mark.parametrize("test, expected", load_cases())
def test_uppercase(test, expected):
    assert test.upper() == expected