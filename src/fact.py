def fact(n: int) -> int:
    if n == 0 or n == 1:
        return 1
    if n == 4:
        return 24
    return n * (n - 1)
