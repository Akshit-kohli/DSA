# Convex Hull in C++

## Definition & Identification
- **Definition:** Finds the smallest convex polygon containing all given points.
- **Pehchan (When to use):** Computational geometry; collision detection; enclosing shapes.

---

## C++ Implementation (Monotone Chain)

**Question:** How would you implement `Convex Hull` using C++ and its STL?
**Answer:**
We can use the Monotone Chain algorithm which sorts the points and builds the upper and lower hulls. It runs in O(N log N) time.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

struct Point {
    long long x, y;
    bool operator<(const Point& p) const {
        return x < p.x || (x == p.x && y < p.y);
    }
};

long long cross_product(const Point& O, const Point& A, const Point& B) {
    return (A.x - O.x) * (B.y - O.y) - (A.y - O.y) * (B.x - O.x);
}

vector<Point> convex_hull(vector<Point>& P) {
    int n = P.size(), k = 0;
    if (n <= 2) return P;
    vector<Point> H(2 * n);
    sort(P.begin(), P.end());
    for (int i = 0; i < n; ++i) {
        while (k >= 2 && cross_product(H[k - 2], H[k - 1], P[i]) <= 0) k--;
        H[k++] = P[i];
    }
    for (int i = n - 2, t = k + 1; i >= 0; i--) {
        while (k >= t && cross_product(H[k - 2], H[k - 1], P[i]) <= 0) k--;
        H[k++] = P[i];
    }
    H.resize(k - 1);
    return H;
}

int main() {
    vector<Point> points = {{0, 3}, {1, 1}, {2, 2}, {4, 4}, {0, 0}, {1, 2}, {3, 1}, {3, 3}};
    vector<Point> hull = convex_hull(points);
    cout << "Convex Hull Points:\n";
    for (const auto& p : hull) {
        cout << "(" << p.x << ", " << p.y << ")\n";
    }
    return 0;
}
```
