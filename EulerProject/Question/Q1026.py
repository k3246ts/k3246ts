'''
Created on 2026. 12. 30.

Rainbow Necklaces
Problem 1026
Let c > 1 be an integer. A necklace is formed by stringing together a sequence of coloured beads in a circle, each bead having one of c different available colours. Such a necklace is called a rainbow necklace with c colours if some arc of the circle consists of exactly c beads whose colours are a permutation of the c available colours.

For instance, if c = 4, with the colours numbered 1, 2, 3, 4, then the sequence 41311222, when arranged in a circle, forms a rainbow necklace, since 2413 occurs as an arc of the circle. On the other hand, the sequence 11223344 does not form a rainbow necklace when arranged in a circle, despite containing beads of all four colours, because no arc of four beads has one bead of each of the four colours.

We consider two rainbow necklaces equivalent if one can be obtained from the other by rotation.

Let Q(c, n) be the number of inequivalent rainbow necklaces with c colours that have exactly n beads.

You are given: Q(2, 5) = 6, Q(3, 7) = 240, and Q(3, 35) = 721174395 (mod 10^9 + 7).

Determine Q(5, 10^6 + 1) and give your answer modulo 10^9 + 7.

Answer 445425571
'''

from itertools import permutations
import math
from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from EulerProject.Common.math_utils import divisors, totient

MOD = 10**9 + 7


def build_automaton(c):
    """Build the distinct-suffix DFA for words avoiding any length-c rainbow arc.

    States are tuples of k distinct colours (1 <= k <= c - 1). For any d >= c,
    the number of rainbow-free circular words of length d equals Tr(A^d), where
    A is this DFA's adjacency matrix. By S_c symmetry, all states of the same
    length k share the same diagonal entry (A^d)_{u, u}.
    """
    states = []
    for k in range(1, c):
        states.extend(permutations(range(c), k))
    idx = {s: i for i, s in enumerate(states)}
    n_states = len(states)

    adj = [[] for _ in range(n_states)]
    for i, s in enumerate(states):
        for x in range(c):
            if x in s:
                j = s.index(x)
                adj[i].append(idx[s[j + 1 :] + (x,)])
            elif len(s) < c - 1:
                adj[i].append(idx[s + (x,)])

    reps = [(idx[tuple(range(k))], math.perm(c, k)) for k in range(1, c)]
    return n_states, adj, reps


def step_vec(vec, adj, mod=MOD):
    nvec = [0] * len(vec)
    for u, val in enumerate(vec):
        if val:
            for v in adj[u]:
                nvec[v] = (nvec[v] + val) % mod
    return nvec


def berlekamp_massey(seq, mod=MOD):
    """Return shortest linear recurrence rec such that seq[n] = sum(rec[i] * seq[n-1-i])."""
    C = [1]
    B = [1]
    L = 0
    m = 1
    b = 1
    for n, val in enumerate(seq):
        d = val
        for i in range(1, L + 1):
            d = (d + C[i] * seq[n - i]) % mod
        if d == 0:
            m += 1
        else:
            T = C[:]
            coef = d * pow(b, mod - 2, mod) % mod
            if len(C) < len(B) + m:
                C.extend([0] * (len(B) + m - len(C)))
            for i, bi in enumerate(B):
                C[i + m] = (C[i + m] - coef * bi) % mod
            if 2 * L <= n:
                L = n + 1 - L
                B = T
                b = d
                m = 1
            else:
                m += 1
    return [(-C[i]) % mod for i in range(1, L + 1)]


def eval_linear_recurrence(init, rec, n, mod=MOD):
    """Evaluate the n-th term of a linear recurrence in O(L^2 log n) via polynomial exponentiation."""
    L = len(rec)
    if n < len(init):
        return init[n] % mod

    def poly_mul(a, b):
        res = [0] * (2 * L - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    res[i + j] = (res[i + j] + ai * bj) % mod
        for k in range(2 * L - 2, L - 1, -1):
            ck = res[k]
            if ck:
                for i in range(L):
                    res[k - 1 - i] = (res[k - 1 - i] + ck * rec[i]) % mod
        return res[:L]

    res = [0] * L
    res[0] = 1
    base = [0] * L
    if L > 1:
        base[1] = 1
    else:
        base[0] = rec[0] % mod

    exp = n
    while exp > 0:
        if exp & 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        exp >>= 1

    return sum(res[i] * init[i] for i in range(L)) % mod


def _annihilates_all_reps(rec, krylov, n_states, mod):
    L = len(rec)
    if any(len(vecs) <= L for vecs in krylov):
        return False
    for vecs in krylov:
        for j in range(n_states):
            val = vecs[L][j]
            for i in range(L):
                val = (val - rec[i] * vecs[L - 1 - i][j]) % mod
            if val != 0:
                return False
    return True


def rainbow_necklaces(c, n, mod=MOD):
    """Compute Q(c, n) modulo mod using Burnside's lemma and DFA trace recurrence."""
    if c <= 1:
        raise ValueError("c must be > 1")
    if n <= 0:
        raise ValueError("n must be > 0")

    n_states, adj, reps = build_automaton(c)
    max_sample = 2 * n_states + 20
    sample_len = min(max_sample, 200)

    while True:
        traces = [0] * (sample_len + 1)
        krylov = []
        krylov_limit = sample_len // 2
        for start, mult in reps:
            vec = [0] * n_states
            vec[start] = 1
            traces[0] = (traces[0] + mult) % mod
            vecs = [vec]
            for d in range(1, sample_len + 1):
                vec = step_vec(vec, adj, mod)
                traces[d] = (traces[d] + mult * vec[start]) % mod
                if d <= krylov_limit:
                    vecs.append(vec)
            krylov.append(vecs)

        rec = berlekamp_massey(traces, mod)
        if _annihilates_all_reps(rec, krylov, n_states, mod):
            break
        if sample_len >= max_sample:
            raise ValueError("Failed to find an annihilating minimal recurrence.")
        sample_len = min(max_sample, sample_len * 2)

    L = len(rec)
    total = 0
    for d in divisors(n):
        if d >= c:
            tr_d = eval_linear_recurrence(traces[:L], rec, d, mod)
            f_cd = (pow(c, d, mod) - tr_d) % mod
            total = (total + totient(n // d) * f_cd) % mod

    return total * pow(n, mod - 2, mod) % mod


def solve(c=5, n=10**6 + 1, mod=MOD):
    return rainbow_necklaces(c, n, mod)


if __name__ == "__main__":
    print(solve())
