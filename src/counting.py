"""문자 비교 횟수를 세는 버전. 시간 측정에는 쓰지 않는다(세는 비용 때문)."""
from .algorithms import BASE, MOD, build_lps


def _match_count(text, pattern, i):
    c = 0
    for j in range(len(pattern)):
        c += 1
        if text[i + j] != pattern[j]:
            return False, c
    return True, c


def count_naive(text, pattern):
    total = 0
    for i in range(len(text) - len(pattern) + 1):
        total += _match_count(text, pattern, i)[1]
    return total


def count_kmp(text, pattern):
    """LPS 생성 비교까지 포함. 같은 두 글자의 재확인은 한 번으로 센다."""
    total = j = 0
    lps = [0] * len(pattern)
    for i in range(1, len(pattern)):
        while True:
            total += 1
            if pattern[i] == pattern[j]:
                j += 1
                lps[i] = j
                break
            if not j:
                break
            j = lps[j - 1]
    assert lps == build_lps(pattern)
    j = 0
    for char in text:
        while True:
            total += 1
            if char == pattern[j]:
                j += 1
                break
            if not j:
                break
            j = lps[j - 1]
        if j == len(pattern):
            j = lps[j - 1]
    return total


def stats_rabin_karp(text, pattern, mod=MOD):
    """(문자 비교 횟수, 해시 일치 횟수, 그중 거짓 일치 횟수)"""
    n, m = len(text), len(pattern)
    highest = pow(BASE, m - 1, mod)
    ph = th = 0
    for i in range(m):
        ph = (ph * BASE + ord(pattern[i])) % mod
        th = (th * BASE + ord(text[i])) % mod
    comparisons = hits = false_hits = 0
    for i in range(n - m + 1):
        if ph == th:
            ok, c = _match_count(text, pattern, i)
            hits += 1
            comparisons += c
            false_hits += not ok
        if i < n - m:
            th = ((th - ord(text[i]) * highest) * BASE + ord(text[i + m])) % mod
    return comparisons, hits, false_hits
