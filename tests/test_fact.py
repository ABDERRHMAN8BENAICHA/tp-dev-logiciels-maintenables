import pytest

from src.fact import fact


@pytest.mark.parametrize(
    "n, expected_result", [(0, 1), (1, 1), (2, 2), (3, 6), (4, 24)]
)
def test_fact_n_return_expect_result(n: int, expected_result: int):
    actual_result: int = fact(n)
    assert actual_result == expected_result
