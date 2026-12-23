import pytest
from app import add, app


@pytest.mark.parametrize("n", range(39))
def test_add(n):
    assert add(n, 1) == n + 1


def test_health():
    assert app.test_client().get("/health").json == {"status": "ok"}
