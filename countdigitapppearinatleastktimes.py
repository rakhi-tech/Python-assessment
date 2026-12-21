def countFreq(n: int, k: int) -> list[int]:
    result = []
    n = str(n)

    for digit in range(10):
        if n.count(str(digit)) >= k:
            result.append(digit)

    return result