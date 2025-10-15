def fact(n: int) -> int:
    def __n_equal_0_or_1(_n: int) -> bool:
        return _n == 0 or _n == 1

    if __n_equal_0_or_1(n):
        return 1
    return n * fact(n - 1)
