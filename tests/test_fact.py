import pytest

from src.fact import fact

@pytest.mark.parametrize("n", [0, 1])
def test_fact_0_or_1_return_1(n):
    assert fact(n) == 1

def test_fact_2_return_2():
    assert fact(2) == 2
