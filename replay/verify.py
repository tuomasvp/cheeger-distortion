"""Exact integer, rational, and combinatorial checks for
The Exponential Rate of Cheeger Distortion Under Abelianization.
Python 3.10+ standard library only. Run without -O.
"""
from fractions import Fraction as Q
import math

if not __debug__:
    raise RuntimeError("Run without -O")


def check_constants():
    """Verify every explicit constant in Section 7."""
    assert (math.sqrt(2) + 1) ** 2 < 6
    assert 2 * math.sin(math.pi / 8) - 0.5 > 0.25
    assert 32 * math.pi < 101
    c8 = (2 * 16 * 6 + 16 * 101) * Q(9, 4)
    assert c8 == 4068 < 4096
    assert Q(3, 4) * 4096 * 2 == 6144
    assert 2 * 6144 == 12288

    assert 640 * 4096 * 10 < 2 ** 25
    assert math.log(4 * math.pi * (1 + 2 ** 59)) <= 64
    assert (1 + 16 * math.pi * 65) / 2 < 2 ** 12
    assert 1 + 12288 + 35 * (2 ** 53) < 2 ** 60
    print("explicit constants Section 7 OK")


def check_u6_commutator_conjugate_expansions():
    """Verify non-metabelian class-5 commutator-conjugate expansions in U_6(F_5)."""
    p = 5

    def mul(A, B):
        return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(6)) % p for j in range(6)) for i in range(6))

    def inv(A):
        I = tuple(tuple(1 if i == j else 0 for j in range(6)) for i in range(6))
        N = tuple(tuple((A[i][j] - I[i][j]) % p for j in range(6)) for i in range(6))
        res = I
        cur = I
        for k in range(1, 6):
            cur = mul(cur, N)
            sign = -1 if k % 2 else 1
            res = tuple(tuple((res[i][j] + sign * cur[i][j]) % p for j in range(6)) for i in range(6))
        return res

    def comm(A, B):
        return mul(mul(A, B), mul(inv(A), inv(B)))

    def conj(g, x):
        return mul(mul(g, x), inv(g))

    def ut6(seed):
        vals = [(seed * (i + 3) + 7 * j + 1) % p for i in range(6) for j in range(6)]
        M = [[1 if i == j else (vals[i * 6 + j] if j > i else 0) for j in range(6)] for i in range(6)]
        return tuple(tuple(row) for row in M)

    checked = 0
    for s in range(1, 13):
        a1, b1, z1, a2, b2, y1 = [ut6(s * 11 + k) for k in range(6)]
        B1 = comm(a1, b1)
        B2 = comm(a2, b2)
        # Case t_1 = 1, t_2 = 0, b = 0: [[B1, z1], B2] == [B1, B2] * [z1 B1 z1^{-1}, B2]^{-1}
        lhs1 = comm(comm(B1, z1), B2)
        rhs1 = mul(comm(B1, B2), inv(comm(conj(z1, B1), B2)))
        assert lhs1 == rhs1
        # Case t = 0, b = 1: [[B1, B2], y1] == [B1, B2] * [y1 B1 y1^{-1}, y1 B2 y1^{-1}]^{-1}
        lhs2 = comm(comm(B1, B2), y1)
        rhs2 = mul(comm(B1, B2), inv(comm(conj(y1, B1), conj(y1, B2))))
        assert lhs2 == rhs2
        checked += 2
    print("non-metabelian U_6(F_5) commutator-conjugate expansions", checked, "OK")


def check_dihedral_and_word_lengths():
    """Verify word-length recurrence l_c = 3*2^{c-1}-2 and dihedral Cheeger ratios 2^{L-1}."""
    l = 1
    for c in range(1, 12):
        assert l == 3 * (2 ** (c - 1)) - 2
        l = 2 * l + 2
    for L in range(2, 12):
        h_A = Q(2, 4)
        h_G = Q(2, 2 ** (L + 1))
        assert h_A / h_G == 2 ** (L - 1)
    print("word lengths and dihedral 2^(L-1) ratios OK")


def check_lemma6_sine_bounds():
    """Verify Lemma 6 sine-squared average >= 1/32 and max <= 10 on fine grids."""
    checks = 0
    for r in (1, 2, 3, 4, 5, 8, 16, 32):
        for denom in (2, 3, 4, 7, 13, 29, 64):
            for num in range(1, denom // 2 + 1):
                u = num / denom
                s2 = [math.sin(math.pi * a * u) ** 2 for a in range(1, r + 1)]
                avg_s2 = sum(s2) / r
                max_s2 = max(s2)
                ref = min(1.0, (r * u) ** 2)
                assert avg_s2 >= ref / 32.0 - 1e-12
                assert max_s2 <= 10.0 * ref + 1e-12
                checks += 1
    print("Lemma 6 sine-squared checks", checks, "OK")


def check_binary_cycle_indicators():
    """Exhaustively check Lemma 6.1 (eq. 6.1) on all binary indicators on C_2, C_4, C_8, C_16."""
    total = 0
    max_ratio = 0.0
    for r in (1, 2, 3, 4):
        N = 1 << r
        weights = [0.0] * N
        for k in range(1, N):
            v2 = (k & -k).bit_length() - 1
            e = r - v2
            weights[k] = 2.0 ** (-e)
        cos_t = [[math.cos(2 * math.pi * k * x / N) for x in range(N)] for k in range(N)]
        sin_t = [[math.sin(2 * math.pi * k * x / N) for x in range(N)] for k in range(N)]
        for mask in range(1 << N):
            shifted = ((mask >> 1) | ((mask & 1) << (N - 1)))
            trans = (mask ^ shifted).bit_count()
            total += 1
            if trans == 0:
                continue
            dz = trans / N
            ones = [x for x in range(N) if (mask >> x) & 1]
            lhs = 0.0
            for k in range(1, N):
                re = sum(cos_t[k][x] for x in ones) / N
                im = sum(sin_t[k][x] for x in ones) / N
                lhs += weights[k] * (re * re + im * im)
            ratio = lhs / dz
            if ratio > max_ratio:
                max_ratio = ratio
            assert ratio <= 1.0 + 1e-12
    print("exhaustive binary cycle indicators", total, f"max ratio {max_ratio:.6f} <= 1 OK")


if __name__ == "__main__":
    check_constants()
    check_u6_commutator_conjugate_expansions()
    check_dihedral_and_word_lengths()
    check_lemma6_sine_bounds()
    check_binary_cycle_indicators()
