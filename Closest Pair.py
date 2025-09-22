from math import hypot
from typing import List, Tuple

Point = Tuple[float, float]
Pair  = Tuple[Point, Point]

def closest_pair_bruteforce(pts: List[Point]) -> Tuple[float, Pair]:
    n = len(pts)
    best_d = float("inf")
    best_pair = (pts[0], pts[1])
    for i in range(n-1):
        x1, y1 = pts[i]
        for j in range(i+1, n):
            x2, y2 = pts[j]
            d = hypot(x1 - x2, y1 - y2)
            if d < best_d:
                best_d = d
                best_pair = (pts[i], pts[j])
    return best_d, best_pair

def closest_pair(points: List[Point]) -> Tuple[float, Pair]:
    Px = sorted(points)
    Py = sorted(points, key=lambda p: p[1])

    def solve(Px: List[Point], Py: List[Point]) -> Tuple[float, Pair]:
        n = len(Px)
        if n <= 3:
            return closest_pair_bruteforce(Px)

        mid = n // 2
        midx = Px[mid][0]
        Lx, Rx = Px[:mid], Px[mid:]

        Ly, Ry = [], []
        for p in Py:
            (Ly if p[0] <  midx else Ry).append(p)

        dl, pair_l = solve(Lx, Ly)
        dr, pair_r = solve(Rx, Ry)
        d, best_pair = (dl, pair_l) if dl < dr else (dr, pair_r)

        strip = [p for p in Py if abs(p[0] - midx) < d]
        m = len(strip)
        for i in range(m):
            for j in range(i+1, min(i+7, m)):
                p, q = strip[i], strip[j]
                dist = hypot(p[0]-q[0], p[1]-q[1])
                if dist < d:
                    d, best_pair = dist, (p, q)
        return d, best_pair

    return solve(Px, Py)

# 예시
pts = [(1,2),(2,3),(4,5),(7,8),(2,2)]
print("브루트포스:", closest_pair_bruteforce(pts))
print("분할정복:", closest_pair(pts))
