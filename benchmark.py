"""모든 실험을 재현한다:  python3 benchmark.py  (결과는 results/*.csv)"""
import csv
import platform
import random
import statistics
import time
import tracemalloc
from pathlib import Path

from src.algorithms import MOD, kmp, naive, naive_slice, rabin_karp
from src.counting import count_kmp, count_naive, stats_rabin_karp

ALGORITHMS = {'Naive': naive, 'KMP': kmp, 'Rabin-Karp': rabin_karp, 'Naive(slice)': naive_slice}
SIZES = [1000, 5000, 10000, 50000, 100000, 200000]
LENGTHS = [4, 8, 16, 32, 64, 128, 256, 512]
CASES = ('random', 'worst', 'frequent')
REPEATS = 7
OUT = Path(__file__).parent / 'results'


def inputs(case, n, m=None):
    if case == 'random':          # 일치가 거의 없는 무작위 문자열
        rng = random.Random(2026 + n)
        return ''.join(rng.choices('abcd', k=n)), 'abcaabca'
    if case == 'worst':           # Naive 최악: 마지막 글자에서만 실패
        m = m or 16
        return 'a' * n, 'a' * (m - 1) + 'b'
    if case == 'frequent':        # 일치가 매우 많음
        return 'ab' * (n // 2), 'abab'
    raise ValueError(case)


def measure(f, *args):
    times = []
    for _ in range(REPEATS):
        start = time.perf_counter_ns()
        f(*args)
        times.append((time.perf_counter_ns() - start) / 1e6)
    return round(statistics.median(times), 4)


def save(name, rows):
    with open(OUT / name, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print('saved results/' + name)


def timing_row(text, pattern, **extra):
    expected = naive_slice(text, pattern)
    for name, f in ALGORITHMS.items():
        assert f(text, pattern) == expected, name
        yield dict(extra, n=len(text), m=len(pattern), algorithm=name,
                   median_ms=measure(f, text, pattern), matches=len(expected))


def main():
    OUT.mkdir(exist_ok=True)
    save('time_by_n.csv', [r for c in CASES for n in SIZES
                           for r in timing_row(*inputs(c, n), case=c)])
    save('time_by_m.csv', [r for m in LENGTHS
                           for r in timing_row(*inputs('worst', 50000, m), case='worst')])
    rows = []
    for c in CASES:
        text, pattern = inputs(c, 50000)
        rows.append({'case': c, 'n': len(text), 'm': len(pattern),
                     'Naive': count_naive(text, pattern), 'KMP': count_kmp(text, pattern),
                     'Rabin-Karp': stats_rabin_karp(text, pattern)[0]})
    save('comparisons.csv', rows)

    rows = []                     # 일치가 없는 입력으로 결과 리스트의 영향을 제거
    text = 'a' * 20000
    for m in (10, 100, 1000, 10000):
        for name, f in list(ALGORITHMS.items())[:3]:
            pattern = 'b' * m
            tracemalloc.start()
            f(text, pattern)
            peak = tracemalloc.get_traced_memory()[1]
            tracemalloc.stop()
            rows.append({'m': m, 'algorithm': name, 'peak_bytes': peak})
    save('memory.csv', rows)

    rows = []
    text, pattern = inputs('random', 50000)
    for mod in (101, 1009, 10007, MOD):
        _, hits, false_hits = stats_rabin_karp(text, pattern, mod)
        rows.append({'mod': mod, 'hash_hits': hits, 'false_hits': false_hits,
                     'median_ms': measure(rabin_karp, text, pattern, mod)})
    save('hash_mod.csv', rows)

    info = f'Python {platform.python_version()} ({platform.python_implementation()}), ' \
           f'{platform.system()} {platform.machine()}'
    (OUT / 'environment.txt').write_text(info + '\n', encoding='utf-8')
    print(info)


if __name__ == '__main__':
    main()
