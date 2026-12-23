"""Home page and Big Picture: in how many ways can you climb n stairs? Three programs, one answer."""
import functools, statistics, timeit
from _harness import env


def ways(n):
    if n < 2:
        return 1
    return ways(n - 1) + ways(n - 2)


def cached():
    @functools.cache
    def ways(n):
        if n < 2:
            return 1
        return ways(n - 1) + ways(n - 2)
    return ways


def loop(n):
    a = b = 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    assert ways(20) == cached()(20) == loop(20)
    print(f"> {env()}; ways(30); median of 5\n")
    print("| program | µs | calls |\n|---|---:|---:|")
    calls = [1, 1]
    for n in range(2, 31):
        calls.append(1 + calls[-1] + calls[-2])
    t = statistics.median(timeit.repeat(lambda: ways(30), number=1, repeat=5)) * 1e6
    print(f"| six lines | {t:,.0f} | {calls[30]:,} |")
    t = statistics.median(timeit.repeat(lambda: cached()(30), number=1000, repeat=5)) * 1e3
    print(f"| with `@cache` | {t:.1f} | 59, of which 28 are answered from the dict |")
    t = statistics.median(timeit.repeat(lambda: loop(30), number=10000, repeat=5)) * 1e2
    print(f"| a loop with two names | {t:.2f} | 1 |")
