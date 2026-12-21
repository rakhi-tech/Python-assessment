def countFreq(n: int) -> list[int]:
    freq = [0] * 10

    for digit in str(n):
        freq[int(digit)] += 1

    return freq