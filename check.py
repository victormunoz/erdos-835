"""Arithmetic checks for the cycle obstruction. Python 3.10+, standard library."""
from math import comb, gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def prime_base(n):
    d = next((p for p in range(2, isqrt(n)+1) if n % p == 0), n)
    while n % d == 0:
        n //= d
    return d if n == 1 else 1


def wang(m, r, q):
    # All invariant sets of size < k, up to permutations of cycles and fixed points.
    k = m*q+r
    tests = 0
    for j in range(m+1):
        for b in range(2*r+1):
            u = j*q+b
            if u >= k:
                continue
            lam, rem = divmod(comb(2*k-u, k-u), k+1)
            assert rem == 0
            inv = comb(2*m-j, m-j)*comb(2*r-b, r-b) if b <= r else 0
            tests += 1
            if (r+1)*(lam % q) > inv:
                return False, tests
    return True, tests


def obstruction(m, r, q):
    assert prime(q) and 1 <= r <= q-2 and m >= 1
    a = (m+1)*pow(r+1, -1, q) % q
    if a*(r+1) < m+1:
        return None
    for t in range(1, m+1):
        if comb(m+t, t) % (r+1):
            den = comb(m+t, t-1)
            return t, (comb(2*m, m-1)+den-1)//den
    return None


if __name__ == "__main__":
    for m in range(1, 301):
        assert gcd(*(comb(m+t, t) for t in range(1, m+1))) == prime_base(m+1)
    for m, r, q in [(5, 1, 7), (11, 1, 19)]:
        k = m*q+r
        assert prime(k+1)
        passed, tests = wang(m, r, q)
        assert passed
        print("k, q, invariant types tested, (t, local bound):", k, q, tests,
              obstruction(m, r, q))
    # Restrict to nontrivial fixed slices known to be feasible (r=1,2).
    rows = []
    for r in (1, 2):
        for q in range(r+2, 501):
            if not prime(q):
                continue
            for m in range(1, (500-r)//q+1):
                k = m*q+r
                if k < 16 or not prime(k+1):
                    continue
                witness = obstruction(m, r, q)
                if witness and wang(m, r, q)[0]:
                    rows.append((k, q, m, r, *witness))
    print("Passing Wang 4.1 but excluded here, 16 <= k <= 500, r=1,2:", len(rows))
    print("k q m r t lower_bound")
    for row in sorted(rows):
        print(*row)

    removed = [k for k, q, m, r, t, bound in rows if (comb(2*k, k)//(k+1)) % 3]
    print("Separately excluded for full colorings:", sorted(removed))
    print("Remaining cycle types:", len(rows)-len(removed))
