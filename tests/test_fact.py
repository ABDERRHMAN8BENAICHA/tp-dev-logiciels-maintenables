from src.fact import fact


def test_fact_is_callable():
    fact(0)

def test_fact_0_return_1():
    assert fact(0) == 1

