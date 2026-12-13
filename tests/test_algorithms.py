import random
import unittest

from src.algorithms import kmp, naive, naive_slice, rabin_karp
from src.counting import count_kmp, count_naive, stats_rabin_karp

ALL = (naive, naive_slice, kmp, rabin_karp)


class AlgorithmTests(unittest.TestCase):
    def test_examples(self):
        cases = [('banana', 'ana', [1, 3]), ('aaaa', 'aa', [0, 1, 2]), ('abc', 'd', []),
                 ('', '', [0]), ('abc', '', [0, 1, 2, 3]), ('abc', 'abcd', []),
                 ('가나다가나', '가나', [0, 3])]
        for text, pattern, expected in cases:
            for f in ALL:
                with self.subTest(f=f.__name__, text=text, pattern=pattern):
                    self.assertEqual(f(text, pattern), expected)

    def test_random_against_python_oracle(self):
        rng = random.Random(2026)
        for _ in range(1000):
            text = ''.join(rng.choices('abc', k=rng.randrange(60)))
            pattern = ''.join(rng.choices('abc', k=rng.randrange(1, 12)))
            expected = [i for i in range(len(text)) if text.startswith(pattern, i)]
            for f in ALL:
                self.assertEqual(f(text, pattern), expected)
            # 충돌이 많은 작은 mod 에서도 정답이어야 한다.
            self.assertEqual(rabin_karp(text, pattern, mod=5), expected)

    def test_counts(self):
        self.assertEqual(count_naive('aaaa', 'ab'), 6)
        self.assertLessEqual(count_kmp('a' * 100, 'aaab'), 2 * (100 + 4))
        self.assertEqual(stats_rabin_karp('abcabc', 'abc'), (6, 2, 0))


if __name__ == '__main__':
    unittest.main()
