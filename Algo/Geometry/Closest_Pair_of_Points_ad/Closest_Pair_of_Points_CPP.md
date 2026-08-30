# Closest Pair of Points in C++

## Definition & Identification
- **Definition:** Finds the two closest points in a set of points.
- **Pehchan (When to use):** O(N log N) divide and conquer geometry.

---

## C++ Implementation (Divide and Conquer)

**Question:** How would you implement `Closest Pair of Points` using C++ and its STL?
**Answer:**
We use a Divide and Conquer approach. Points are sorted by X-coordinate, and recursively divided into halves. The closest pair is either entirely in one half, or crosses the dividing line.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>
#include <cfloat>

using namespace std;

struct Point {
    double x, y;
};

bool compareX(const Point& p1, const Point& p2) {
    return p1.x < p2.x;
}

bool compareY(const Point& p1, const Point& p2) {
    return p1.y < p2.y;
}

double dist(Point p1, Point p2) {
    return sqrt((p1.x - p2.x) * (p1.x - p2.x) + (p1.y - p2.y) * (p1.y - p2.y));
}

double stripClosest(vector<Point>& strip, double d) {
    double min_d = d;
    sort(strip.begin(), strip.end(), compareY);

    for (size_t i = 0; i < strip.size(); ++i) {
        for (size_t j = i + 1; j < strip.size() && (strip[j].y - strip[i].y) < min_d; ++j) {
            if (dist(strip[i], strip[j]) < min_d) {
                min_d = dist(strip[i], strip[j]);
            }
        }
    }
    return min_d;
}

double closestUtil(vector<Point>& P, int left, int right) {
    if (right - left <= 3) {
        double min_d = FLT_MAX;
        for (int i = left; i < right; ++i) {
            for (int j = i + 1; j < right; ++j) {
                if (dist(P[i], P[j]) < min_d) {
                    min_d = dist(P[i], P[j]);
                }
            }
        }
        return min_d;
    }

    int mid = left + (right - left) / 2;
    Point midPoint = P[mid];

    double dl = closestUtil(P, left, mid);
    double dr = closestUtil(P, mid, right);
    double d = min(dl, dr);

    vector<Point> strip;
    for (int i = left; i < right; i++) {
        if (abs(P[i].x - midPoint.x) < d) {
            strip.push_back(P[i]);
        }
    }

    return min(d, stripClosest(strip, d));
}

double closestPair(vector<Point>& P) {
    sort(P.begin(), P.end(), compareX);
    return closestUtil(P, 0, P.size());
}

int main() {
    vector<Point> points = {{2, 3}, {12, 30}, {40, 50}, {5, 1}, {12, 10}, {3, 4}};
    cout << "The smallest distance is " << closestPair(points) << endl;
    return 0;
}
```
