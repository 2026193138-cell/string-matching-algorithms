"""세 가지 문자열 검색. 모두 패턴이 나타나는 모든 시작 위치를 반환한다.
공정한 비교를 위해 문자 비교는 모두 파이썬 반복문으로 한다.
naive_slice 는 참고용(슬라이스 비교 = CPython 내부 C 코드)이다."""

BASE, MOD = 257, 1_000_000_007


def _match_at(text, pattern, i):
    """text[i:]가 pattern으로 시작하는지 한 글자씩 확인한다."""
    j, m = 0, len(pattern)
    while j < m and text[i + j] == pattern[j]:
        j += 1
    return j == m


def naive(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))
    return [i for i in range(len(text) - len(pattern) + 1) if _match_at(text, pattern, i)]


def naive_slice(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))
    m = len(pattern)
    return [i for i in range(len(text) - m + 1) if text[i:i + m] == pattern]


def build_lps(pattern):
    """lps[i]: pattern[:i+1]의 진접두사이면서 접미사인 가장 긴 길이."""
    lps = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j
    return lps


def kmp(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))
    m, lps, result, j = len(pattern), build_lps(pattern), [], 0
    for i, char in enumerate(text):
        while j and char != pattern[j]:
            j = lps[j - 1]
        if char == pattern[j]:
            j += 1
        if j == m:
            result.append(i - m + 1)
            j = lps[j - 1]
    return result


def rabin_karp(text, pattern, mod=MOD):
    if not pattern:
        return list(range(len(text) + 1))
    n, m = len(text), len(pattern)
    if m > n:
        return []
    highest = pow(BASE, m - 1, mod)
    ph = th = 0
    for i in range(m):
        ph = (ph * BASE + ord(pattern[i])) % mod
        th = (th * BASE + ord(text[i])) % mod
    result = []
    for i in range(n - m + 1):
        # 해시가 같아도 충돌일 수 있으므로 반드시 다시 확인한다.
        if ph == th and _match_at(text, pattern, i):
            result.append(i)
        if i < n - m:
            th = ((th - ord(text[i]) * highest) * BASE + ord(text[i + m])) % mod
    return result
