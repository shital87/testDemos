import pytest


@pytest.mark.smoketest
def test_first_program():
    msg="hello world"
    assert msg == "hello world"