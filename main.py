import os
from array import array

INF = 1 << 30


def tour(n, d):
    # Held-Karp over subsets of cities 1..n-1 (m = n-1 <= 15 of them).
    # dp[mask * m + last] = cheapest path from city 0 visiting exactly the
    # cities in mask and ending at city last+1.
    m = n - 1
    size = 1 << m
    d = [tuple(row) for row in d]
    dp = array("i", [INF]) * (size * m)
    for j in range(m):
        dp[(1 << j) * m + j] = d[0][j + 1]
    full = size - 1
    for mask in range(size):
        base = mask * m
        rest = full ^ mask
        if not rest:
            continue
        bits = mask
        while bits:
            low = bits & -bits
            last = low.bit_length() - 1
            bits ^= low
            cur = dp[base + last]
            if cur == INF:
                continue
            row = d[last + 1]
            nxt_bits = rest
            while nxt_bits:
                low2 = nxt_bits & -nxt_bits
                nxt = low2.bit_length() - 1
                nxt_bits ^= low2
                idx = (mask | low2) * m + nxt
                val = cur + row[nxt + 1]
                if val < dp[idx]:
                    dp[idx] = val
    base = full * m
    return min(dp[base + j] + d[j + 1][0] for j in range(m))


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    idx = 1
    answers = []
    for _ in range(nums[0]):
        n = nums[idx]
        idx += 1
        d = [nums[idx + i * n:idx + (i + 1) * n] for i in range(n)]
        idx += n * n
        answers.append(str(tour(n, d)))
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
