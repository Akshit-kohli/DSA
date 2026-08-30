# Closest Pair of Points

## Definition
**What it does:** Finds the two closest points in a set of points.

## Identification (Pehchan)
**When to use it / Signature Trait:** O(N log N) divide and conquer geometry.

---

## Information
`Closest Pair of Points` is a classic algorithm in computer science.

## C Implementation

### Array Implementation (Divide and Conquer)
```c
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <float.h>

typedef struct {
    double x, y;
} Point;

int compareX(const void* a, const void* b) {
    Point *p1 = (Point *)a, *p2 = (Point *)b;
    return (p1->x != p2->x) ? (p1->x < p2->x ? -1 : 1) : (p1->y < p2->y ? -1 : 1);
}

int compareY(const void* a, const void* b) {
    Point *p1 = (Point *)a, *p2 = (Point *)b;
    return (p1->y != p2->y) ? (p1->y < p2->y ? -1 : 1) : (p1->x < p2->x ? -1 : 1);
}

double dist(Point p1, Point p2) {
    return sqrt((p1.x - p2.x)*(p1.x - p2.x) + (p1.y - p2.y)*(p1.y - p2.y));
}

double min(double x, double y) {
    return (x < y) ? x : y;
}

double stripClosest(Point strip[], int size, double d) {
    double min_d = d;
    qsort(strip, size, sizeof(Point), compareY);

    for (int i = 0; i < size; ++i) {
        for (int j = i + 1; j < size && (strip[j].y - strip[i].y) < min_d; ++j) {
            if (dist(strip[i], strip[j]) < min_d) {
                min_d = dist(strip[i], strip[j]);
            }
        }
    }
    return min_d;
}

double closestUtil(Point P[], int n) {
    if (n <= 3) {
        double min_d = FLT_MAX;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                if (dist(P[i], P[j]) < min_d)
                    min_d = dist(P[i], P[j]);
        return min_d;
    }

    int mid = n / 2;
    Point midPoint = P[mid];

    double dl = closestUtil(P, mid);
    double dr = closestUtil(P + mid, n - mid);
    double d = min(dl, dr);

    Point* strip = (Point*)malloc(n * sizeof(Point));
    int j = 0;
    for (int i = 0; i < n; i++) {
        if (fabs(P[i].x - midPoint.x) < d) {
            strip[j] = P[i];
            j++;
        }
    }

    double min_d = min(d, stripClosest(strip, j, d));
    free(strip);
    return min_d;
}

double closestPair(Point P[], int n) {
    qsort(P, n, sizeof(Point), compareX);
    return closestUtil(P, n);
}

int main() {
    Point points[] = {{2, 3}, {12, 30}, {40, 50}, {5, 1}, {12, 10}, {3, 4}};
    int n = sizeof(points) / sizeof(points[0]);
    printf("The smallest distance is %f\n", closestPair(points, n));
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N log^2 N) or O(N log N) depending on sort inside merge. Here it is O(N log^2 N) because of sorting by Y at each merge step.
- **Space Complexity:** O(N) for recursive call stacks and auxiliary structures.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving geometric problems efficiently.
- Significantly faster than the naive O(N^2) approach.

### Negatives:
- More complex to implement.
- Recursive overhead.
