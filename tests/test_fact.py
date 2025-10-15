import pytest

from src.fact import fact


@pytest.mark.parametrize("n, expected_result", [(0, 1), (1, 1), (2, 2)])
def test_fact_0_or_1_return_1(n, expected_result):

    actual_result = fact(n)
    assert actual_result == expected_result
