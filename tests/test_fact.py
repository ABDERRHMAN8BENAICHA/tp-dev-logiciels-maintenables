import pytest

from src.fact import fact


@pytest.mark.parametrize("n, expected_result", [(0, 1), (1, 1), (2, 2), (3, 6)])
def test_fact_0_or_1_return_1(n: int, expected_result: int):
    actual_result: int = fact(n)
    assert actual_result == expected_result
